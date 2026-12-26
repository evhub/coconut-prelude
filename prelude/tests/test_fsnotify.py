#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x38a17cf0

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_fsnotify.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the fsnotify package, mostly its own."""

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



import os  #3 (line in Coconut source)
import time  #4 (line in Coconut source)
if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

import pytest  #7 (line in Coconut source)

from prelude.System.FSNotify import WatchManager  #9 (line in Coconut source)
from prelude.System.FSNotify import defaultConfig  #9 (line in Coconut source)
from prelude.System.FSNotify import withManagerConf  #9 (line in Coconut source)
from prelude.System.FSNotify import withManager  #9 (line in Coconut source)
from prelude.System.FSNotify import watchDirChan  #9 (line in Coconut source)
from prelude.System.FSNotify import watchTreeChan  #9 (line in Coconut source)
from prelude.System.FSNotify import watchDir  #9 (line in Coconut source)
from prelude.System.FSNotify import watchTree  #9 (line in Coconut source)
from prelude.System.FSNotify import EventIsDirectory  #9 (line in Coconut source)
from prelude.System.FSNotify import Event  #9 (line in Coconut source)
from prelude.System.FSNotify import WatchMode  #9 (line in Coconut source)
from prelude.System.FSNotify import ThreadingMode  #9 (line in Coconut source)
from prelude.System.FSNotify import WatchConfig  #9 (line in Coconut source)
from prelude.System.FSNotify import act  #9 (line in Coconut source)
from prelude.System.FSNotify import IsFile  #9 (line in Coconut source)
from prelude.System.FSNotify import IsDirectory  #9 (line in Coconut source)
from prelude.System.FSNotify import WatchModePoll  #9 (line in Coconut source)
from prelude.System.FSNotify import WatchModeOS  #9 (line in Coconut source)
from prelude.System.FSNotify import SingleThread  #9 (line in Coconut source)
from prelude.System.FSNotify import ThreadPerWatch  #9 (line in Coconut source)
from prelude.System.FSNotify import ThreadPerEvent  #9 (line in Coconut source)
from prelude.base.do_notation import do  #32 (line in Coconut source)
from prelude.base.io import IO  #33 (line in Coconut source)
from prelude.base.io import unIO  #33 (line in Coconut source)
from prelude.base.types import Unit  #34 (line in Coconut source)
from prelude.Control.Concurrent import myThreadId  #35 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #35 (line in Coconut source)
from prelude.Control.Concurrent.Chan import Chan  #36 (line in Coconut source)
from prelude.Control.Concurrent.Chan import newChan  #36 (line in Coconut source)
from prelude.Control.Concurrent.Chan import readChan  #36 (line in Coconut source)
from prelude.System.FSNotify.Devel import treeExtAny  #37 (line in Coconut source)
from prelude.System.FSNotify.Devel import treeExtExists  #37 (line in Coconut source)
from prelude.System.FSNotify.Linux import available  #38 (line in Coconut source)

from prelude.tests.helpers import raised  #40 (line in Coconut source)

POLL = WatchModePoll(20000)  #42 (line in Coconut source)
MODES = [POLL, WatchModeOS()] if available else [POLL,]  #43 (line in Coconut source)
native = pytest.mark.skipif(not available, reason="needs inotify")  #44 (line in Coconut source)

FILE, DIRECTORY = IsFile(), IsDirectory()  #46 (line in Coconut source)


def seen(event: Event) -> (_coconut.typing.Tuple[str, str, EventIsDirectory]):  #49 (line in Coconut source)
    return (type(event).__name__, os.path.basename(event.eventPath), event.eventIsDirectory)  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seen)  #49 (line in Coconut source)


def eventually(events: T.List[T.Any], count_: int) -> T.List[T.Any]:  #53 (line in Coconut source)
    """The events, once there are enough, and a moment for there to be more."""  #54 (line in Coconut source)
    end = time.monotonic() + 10  #55 (line in Coconut source)
    while len(events) < count_ and time.monotonic() < end:  #56 (line in Coconut source)
        time.sleep(0.01)  #57 (line in Coconut source)
    time.sleep(0.06)  #58 (line in Coconut source)
    return list(events)  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eventually)  #53 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def watching(  #62 (line in Coconut source)
    mode: WatchMode,  #63 (line in Coconut source)
    recursive: bool,  #64 (line in Coconut source)
    root: T.Any,  #65 (line in Coconut source)
    act_: _coconut.typing.Callable[[], T.Any],  #66 (line in Coconut source)
    expected: T.List[T.Any],  #67 (line in Coconut source)
    threads: ThreadingMode=SingleThread()  #68 (line in Coconut source)
    ) -> T.List[T.Any]:  #69 (line in Coconut source)
    """What's reported about what a function does."""  #70 (line in Coconut source)
    events: T.List[T.Any] = []  #71 (line in Coconut source)
    config = defaultConfig._replace(confWatchMode=mode, confThreadingMode=threads)  #72 (line in Coconut source)

    @do  #74 (line in Coconut source)
    async def body(manager: WatchManager) -> IO[T.List[T.Any]]:  #75 (line in Coconut source)
        await (watchTree if recursive else watchDir)(manager, str(root), act, lambda e: IO(lambda: events.append(seen(e))))  # NOQA (a test's log)  #76 (line in Coconut source)
        await IO(act_)  #77 (line in Coconut source)
        return IO(lambda: eventually(events, len(expected)))  #78 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(body, None, lambda: {"WatchManager": lambda: WatchManager, "IO": lambda: IO, "T": lambda: T})  #74 (line in Coconut source)


    return _coconut_tail_call_of(unIO)(withManagerConf(config, body))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(watching)  #62 (line in Coconut source)


def append(path: T.Any, text: str) -> None:  #83 (line in Coconut source)
    with open(path, "a") as f:  #84 (line in Coconut source)
        f.write(text)  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(append)  #83 (line in Coconut source)


@pytest.mark.parametrize("mode", MODES, ids=repr)  #88 (line in Coconut source)
@pytest.mark.parametrize("threads, recursive, nested", [  #89 (line in Coconut source)
    (SingleThread(), False, True),  #90 (line in Coconut source)
    (SingleThread(), True, True),  #91 (line in Coconut source)
    (ThreadPerWatch(), False, False),  #92 (line in Coconut source)
    (ThreadPerEvent(), True, False)])  #93 (line in Coconut source)
def test_events(  #95 (line in Coconut source)
    tmp_path,  #96 (line in Coconut source)
    threads: ThreadingMode,  #97 (line in Coconut source)
    mode: WatchMode,  #98 (line in Coconut source)
    recursive: bool,  #99 (line in Coconut source)
    nested: bool):  #100 (line in Coconut source)
    inside = tmp_path / "sub"  #102 (line in Coconut source)
    inside.mkdir()  #103 (line in Coconut source)
    where_ = inside if nested else tmp_path  #104 (line in Coconut source)
    (where_ / "old").write_text("x")  #105 (line in Coconut source)
    (where_ / "old_directory").mkdir()  #106 (line in Coconut source)
    os.symlink("nowhere", where_ / "broken")  #107 (line in Coconut source)

    def check(act_: _coconut.typing.Callable[[], T.Any], events: T.List[T.Any]) -> None:  #109 (line in Coconut source)
        expected = events if recursive or not nested else []  #110 (line in Coconut source)
        got = watching(mode, recursive, tmp_path, act_, expected, threads)  #111 (line in Coconut source)
        assert (sorted(map(repr, got)) if threads == ThreadPerEvent() else got) == (  #112 (line in Coconut source)
            sorted(map(repr, expected)) if threads == ThreadPerEvent() else expected)  #113 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, lambda: {"_coconut": lambda: _coconut, "T": lambda: T})  #109 (line in Coconut source)


    polled = mode == POLL  #116 (line in Coconut source)
    check(  #117 (line in Coconut source)
        lambda: (where_ / "new_directory").mkdir(), [("Added", "new_directory", DIRECTORY),])  #118 (line in Coconut source)
    check(lambda: os.mkfifo(where_ / "new"), [("Added", "new", FILE),])  #120 (line in Coconut source)
    check(lambda: append(where_ / "old", "more"), [("Modified", "old", FILE), *(  #121 (line in Coconut source)
        [] if polled else [("CloseWrite", "old", FILE),])])  #122 (line in Coconut source)
    check(  #124 (line in Coconut source)
        lambda: os.chmod(where_ / "old", 0o600),  #125 (line in Coconut source)
        [] if polled else [("ModifiedAttributes", "old", FILE),])  #126 (line in Coconut source)
    check(lambda: os.rename(where_ / "old", where_ / "older"), [  #128 (line in Coconut source)
        ("Added", "older", FILE), ("Removed", "old", FILE)  #129 (line in Coconut source)
        ] if polled else [("Removed", "old", FILE), ("Added", "older", FILE)])  #130 (line in Coconut source)
    check(lambda: (where_ / "older").unlink(), [("Removed", "older", FILE),])  #131 (line in Coconut source)
    check(  #132 (line in Coconut source)
        lambda: (where_ / "old_directory").rmdir(),  #133 (line in Coconut source)
        [("Removed", "old_directory", DIRECTORY),])  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_events)  #88 (line in Coconut source)


@pytest.mark.parametrize("mode", MODES, ids=repr)  #138 (line in Coconut source)
def test_new_trees(tmp_path, mode: WatchMode):  #139 (line in Coconut source)
    """Whatever is put into a new directory right away is seen, and only once."""  #140 (line in Coconut source)
    outside, root = tmp_path / "outside", tmp_path / "root"  #141 (line in Coconut source)
    os.makedirs(outside / "moved" / "deep")  #142 (line in Coconut source)
    (outside / "moved" / "deep" / "file").write_text("")  #143 (line in Coconut source)
    root.mkdir()  #144 (line in Coconut source)

    def make() -> None:  #146 (line in Coconut source)
        os.makedirs(root / "a" / "b" / "c")  #147 (line in Coconut source)
        consume((os.mkfifo(root / "a" / "b" / f"f{i}") for i in range(20)))  #148 (line in Coconut source)
        os.rename(outside / "moved", root / "moved")  #149 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(make)  #146 (line in Coconut source)


    added = [  #151 (line in Coconut source)
        *(("Added", d, DIRECTORY) for d in ("a", "b", "c", "moved", "deep")),  #152 (line in Coconut source)
        ("Added", "file", FILE),  #153 (line in Coconut source)
        *(("Added", f"f{i}", FILE) for i in range(20))]  #154 (line in Coconut source)
    assert sorted(map(repr, watching(mode, True, root, make, added))) == sorted(  #156 (line in Coconut source)
        map(repr, added))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_new_trees)  #138 (line in Coconut source)


@native  #161 (line in Coconut source)
def test_moved_directory(tmp_path):  #162 (line in Coconut source)
    """Events have a directory's new name, and stop when it leaves."""  #163 (line in Coconut source)
    root, outside = tmp_path / "root", tmp_path / "outside"  #164 (line in Coconut source)
    os.makedirs(root / "one" / "deep")  #165 (line in Coconut source)
    outside.mkdir()  #166 (line in Coconut source)
    paths: T.List[str] = []  #167 (line in Coconut source)

    @do  #169 (line in Coconut source)
    async def body(manager: WatchManager) -> IO[Unit]:  #170 (line in Coconut source)
        await watchTree(manager, str(root), act, lambda e: IO(lambda: paths.append(os.path.relpath(e.eventPath, root))))  # NOQA (a test's log)  #171 (line in Coconut source)
        await IO(lambda: os.rename(root / "one", root / "two"))  #172 (line in Coconut source)
        await threadDelay(200000)  #173 (line in Coconut source)
        await IO(lambda: os.mkfifo(root / "two" / "deep" / "x"))  #174 (line in Coconut source)
        await threadDelay(200000)  #175 (line in Coconut source)
        await IO(lambda: os.rename(root / "two", outside / "two"))  #176 (line in Coconut source)
        await threadDelay(200000)  #177 (line in Coconut source)
        await IO(lambda: os.mkfifo(outside / "two" / "deep" / "y"))  #178 (line in Coconut source)
        return threadDelay(200000)  #179 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(body, None, lambda: {"WatchManager": lambda: WatchManager, "IO": lambda: IO, "Unit": lambda: Unit})  #169 (line in Coconut source)


    unIO(withManager(body))  #181 (line in Coconut source)
    assert paths == ["one", "two", "two/deep", "two/deep/x", "two"]  #182 (line in Coconut source)



@native  #185 (line in Coconut source)
def test_watched_directory_removed(tmp_path):  #186 (line in Coconut source)
    root = tmp_path / "root"  #187 (line in Coconut source)
    os.makedirs(root / "sub")  #188 (line in Coconut source)

    def remove() -> None:  #190 (line in Coconut source)
        (root / "sub").rmdir()  #191 (line in Coconut source)
        root.rmdir()  #192 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(remove)  #190 (line in Coconut source)


    removed = [  #194 (line in Coconut source)
        ("Removed", "sub", DIRECTORY), ("WatchedDirectoryRemoved", "root", DIRECTORY)]  #195 (line in Coconut source)
    assert watching(WatchModeOS(), True, root, remove, removed) == removed  #197 (line in Coconut source)
    assert (  #198 (line in Coconut source)
        (isinstance)(  #200 (line in Coconut source)
        raised(lambda: watching(WatchModeOS(), True, root, lambda: None, [])),  #199 (line in Coconut source)
        FileNotFoundError))  #200 (line in Coconut source)



@pytest.mark.parametrize("mode", MODES, ids=repr)  #204 (line in Coconut source)
def test_stop(tmp_path, mode: WatchMode):  #205 (line in Coconut source)
    """Two watches of the same directory don't affect each other, and one can be stopped twice."""  #206 (line in Coconut source)

    @do  #208 (line in Coconut source)
    async def body(manager: WatchManager) -> IO[(_coconut.typing.Tuple[Event, Event])]:  #209 (line in Coconut source)
        one: Chan[Event] = await newChan  #210 (line in Coconut source)
        two: Chan[Event] = await newChan  #211 (line in Coconut source)
        stop_one = await watchDirChan(manager, str(tmp_path), act, one)  #212 (line in Coconut source)
        await watchTreeChan(  #213 (line in Coconut source)
            manager, str(tmp_path), lambda e: not e.eventPath.endswith("a"), two)  #214 (line in Coconut source)
        await IO(lambda: os.mkfifo(tmp_path / "a"))  #216 (line in Coconut source)
        first = await readChan(one)  #217 (line in Coconut source)
        await stop_one  #218 (line in Coconut source)
        await stop_one  #219 (line in Coconut source)
        await IO(lambda: os.mkfifo(tmp_path / "b"))  #220 (line in Coconut source)
        second = await readChan(two)  #221 (line in Coconut source)
        return IO.__pure__((first, second))  #222 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(body, None, lambda: {"WatchManager": lambda: WatchManager, "IO": lambda: IO, "_coconut": lambda: _coconut, "Event": lambda: Event})  #208 (line in Coconut source)


    a, b = unIO(withManagerConf(defaultConfig._replace(confWatchMode=mode), body))  #224 (line in Coconut source)
    assert (seen(a), seen(b)) == (("Added", "a", FILE), ("Added", "b", FILE))  #225 (line in Coconut source)
    assert a.eventPath == str(tmp_path / "a")  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_stop)  #204 (line in Coconut source)


def test_threads_and_exceptions(tmp_path):  #229 (line in Coconut source)
    """An action's exception is handled, and which thread it's in depends on the mode."""  #230 (line in Coconut source)

    def ran(threads: ThreadingMode, name: str) -> (_coconut.typing.Tuple[int, T.List[str]]):  #232 (line in Coconut source)
        ids: T.List[T.Any] = []  #233 (line in Coconut source)
        errors: T.List[str] = []  #234 (line in Coconut source)
        config = WatchConfig(POLL, threads, lambda e: IO(lambda: errors.append(type(e).__name__)))  # NOQA (a test's log)  #235 (line in Coconut source)

        @do  #237 (line in Coconut source)
        async def action(event: Event) -> IO[Unit]:  #238 (line in Coconut source)
            me = await myThreadId  #239 (line in Coconut source)
            await IO(lambda: ids.append(me))  # NOQA (a test's log)  #240 (line in Coconut source)
            return IO(lambda: () if 1 // 0 else ())  #241 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_def(action, None, lambda: {"Event": lambda: Event, "IO": lambda: IO, "Unit": lambda: Unit})  #237 (line in Coconut source)


        @do  #243 (line in Coconut source)
        async def body(manager: WatchManager) -> IO[T.List[T.Any]]:  #244 (line in Coconut source)
            await watchDir(manager, str(tmp_path), act, action)  #245 (line in Coconut source)
            await watchDir(manager, str(tmp_path), act, action)  #246 (line in Coconut source)
            await IO(lambda: consume((os.mkfifo(tmp_path / f"{name}{i}") for i in range(2))))  #247 (line in Coconut source)
            return IO(lambda: eventually(errors, 4))  #248 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_def(body, None, lambda: {"WatchManager": lambda: WatchManager, "IO": lambda: IO, "T": lambda: T})  #243 (line in Coconut source)


        unIO(withManagerConf(config, body))  #250 (line in Coconut source)
        # (threads that are done might share a number)
        return (len(ids) if threads == ThreadPerEvent() else len(set(ids)), errors)  #252 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(ran, None, lambda: {"ThreadingMode": lambda: ThreadingMode, "str": lambda: str, "_coconut": lambda: _coconut, "int": lambda: int, "T": lambda: T})  #232 (line in Coconut source)


    assert ran(SingleThread(), "a") == (1, ["ZeroDivisionError",] * 4)  #254 (line in Coconut source)
    assert ran(ThreadPerWatch(), "b") == (2, ["ZeroDivisionError",] * 4)  #255 (line in Coconut source)
    assert ran(ThreadPerEvent(), "c") == (4, ["ZeroDivisionError",] * 4)  #256 (line in Coconut source)



def test_devel(tmp_path):  #259 (line in Coconut source)
    (tmp_path / "old.hs").write_text("")  #260 (line in Coconut source)
    any_: T.List[str] = []  #261 (line in Coconut source)
    exists: T.List[str] = []  #262 (line in Coconut source)

    @do  #264 (line in Coconut source)
    async def body(manager: WatchManager) -> IO[T.List[str]]:  #265 (line in Coconut source)
        await treeExtAny(manager, str(tmp_path), ".hs", lambda path: IO(lambda: any_.append(os.path.basename(path))))  # NOQA (a test's log)  #266 (line in Coconut source)
        await treeExtExists(manager, str(tmp_path), ".hs", lambda path: IO(lambda: exists.append(os.path.basename(path))))  # NOQA (a test's log)  #267 (line in Coconut source)
        await IO(lambda: os.mkfifo(tmp_path / "new.hs"))  #268 (line in Coconut source)
        await IO(lambda: os.mkfifo(tmp_path / "new.txt"))  #269 (line in Coconut source)
        await IO(lambda: (tmp_path / "old.hs").unlink())  #270 (line in Coconut source)
        return IO(lambda: eventually(any_, 2))  #271 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(body, None, lambda: {"WatchManager": lambda: WatchManager, "IO": lambda: IO, "T": lambda: T, "str": lambda: str})  #264 (line in Coconut source)


    unIO(withManagerConf(defaultConfig._replace(confWatchMode=POLL), body))  #273 (line in Coconut source)
    assert (any_, exists) == (["new.hs", "old.hs"], ["new.hs",])  #274 (line in Coconut source)
