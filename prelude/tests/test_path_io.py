#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1584e410

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../prelude-source/tests/test_path_io.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests of Path.IO, most of which are the path-io package's own.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



import os  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

import pytest  #8 (line in Coconut source)

from prelude import IO  #10 (line in Coconut source)
from prelude import Just  #10 (line in Coconut source)
from prelude import nothing  #10 (line in Coconut source)
from prelude import _coconut_op_U3e_U3e_U3e_U3d  #10 (line in Coconut source)
from prelude.Path import Abs  #11 (line in Coconut source)
from prelude.Path import Dir  #11 (line in Coconut source)
from prelude.Path import Path  #11 (line in Coconut source)
from prelude.Path import SomeAbs  #11 (line in Coconut source)
from prelude.Path import SomeRel  #11 (line in Coconut source)
from prelude.Path import absdir  #11 (line in Coconut source)
from prelude.Path import dirname  #11 (line in Coconut source)
from prelude.Path import filename  #11 (line in Coconut source)
from prelude.Path import parent  #11 (line in Coconut source)
from prelude.Path import reldir  #11 (line in Coconut source)
from prelude.Path import relfile  #11 (line in Coconut source)
from prelude.Path import _coconut_op_U3c_U2f_U3e  #12 (line in Coconut source)
from prelude.Path.IO import WalkExclude  #13 (line in Coconut source)
from prelude.Path.IO import WalkFinish  #13 (line in Coconut source)
from prelude.Path.IO import copyDirRecur  #13 (line in Coconut source)
from prelude.Path.IO import copyDirRecur_  #13 (line in Coconut source)
from prelude.Path.IO import copyFile  #13 (line in Coconut source)
from prelude.Path.IO import createDirLink  #13 (line in Coconut source)
from prelude.Path.IO import createTempDir  #13 (line in Coconut source)
from prelude.Path.IO import doesDirExist  #13 (line in Coconut source)
from prelude.Path.IO import doesFileExist  #13 (line in Coconut source)
from prelude.Path.IO import ensureDir  #13 (line in Coconut source)
from prelude.Path.IO import findFile  #13 (line in Coconut source)
from prelude.Path.IO import findFiles  #13 (line in Coconut source)
from prelude.Path.IO import forgivingAbsence  #13 (line in Coconut source)
from prelude.Path.IO import getCurrentDir  #13 (line in Coconut source)
from prelude.Path.IO import getFileSize  #13 (line in Coconut source)
from prelude.Path.IO import getHomeDir  #13 (line in Coconut source)
from prelude.Path.IO import getPermissions  #13 (line in Coconut source)
from prelude.Path.IO import getSymlinkTarget  #13 (line in Coconut source)
from prelude.Path.IO import getTempDir  #13 (line in Coconut source)
from prelude.Path.IO import getXdgDir  #13 (line in Coconut source)
from prelude.Path.IO import ignoringAbsence  #13 (line in Coconut source)
from prelude.Path.IO import isSymlink  #13 (line in Coconut source)
from prelude.Path.IO import listDir  #13 (line in Coconut source)
from prelude.Path.IO import listDirRecur  #13 (line in Coconut source)
from prelude.Path.IO import listDirRecurRel  #13 (line in Coconut source)
from prelude.Path.IO import listDirRel  #13 (line in Coconut source)
from prelude.Path.IO import makeAbsolute  #13 (line in Coconut source)
from prelude.Path.IO import makeRelative  #13 (line in Coconut source)
from prelude.Path.IO import openTempFile  #13 (line in Coconut source)
from prelude.Path.IO import removeDirLink  #13 (line in Coconut source)
from prelude.Path.IO import removeDirRecur  #13 (line in Coconut source)
from prelude.Path.IO import removeFile  #13 (line in Coconut source)
from prelude.Path.IO import renameDir  #13 (line in Coconut source)
from prelude.Path.IO import resolveDir  #13 (line in Coconut source)
from prelude.Path.IO import resolveFile  #13 (line in Coconut source)
from prelude.Path.IO import setCurrentDir  #13 (line in Coconut source)
from prelude.Path.IO import setPermissions  #13 (line in Coconut source)
from prelude.Path.IO import walkDir  #13 (line in Coconut source)
from prelude.Path.IO import walkDirAccum  #13 (line in Coconut source)
from prelude.Path.IO import walkDirRel  #13 (line in Coconut source)
from prelude.Path.IO import withCurrentDir  #13 (line in Coconut source)
from prelude.Path.IO import withSystemTempDir  #13 (line in Coconut source)
from prelude.Path.IO import withTempFile  #13 (line in Coconut source)
from prelude.System.Directory import XdgCache  #21 (line in Coconut source)
from prelude.System.Directory import XdgConfig  #21 (line in Coconut source)
from prelude.System.Directory import XdgData  #21 (line in Coconut source)
from prelude.System.Directory import setOwnerWritable  #21 (line in Coconut source)
from prelude.System.Directory import writable  #21 (line in Coconut source)
from prelude.System.IO import hClose  #22 (line in Coconut source)
from prelude.System.IO import hPutStr  #22 (line in Coconut source)
from prelude.base.classes import asTypeOf  #23 (line in Coconut source)
from prelude.base.classes import pure  #23 (line in Coconut source)
from prelude.base.do_notation import do  #24 (line in Coconut source)
from prelude.base.io import unsafePerformIO  #25 (line in Coconut source)


run = unsafePerformIO  #28 (line in Coconut source)

if TYPE_CHECKING:  #30 (line in Coconut source)
    _Found = _coconut.TypeAliasType("_Found", '(_coconut.typing.Tuple[T.List[Path[T.Any, T.Any]], T.List[Path[T.Any, T.Any]]])')  # type: _coconut.typing.TypeAlias  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    _Found = _coconut_type_alias('_Found', '(_coconut.typing.Tuple[T.List[Path[T.Any, T.Any]], T.List[Path[T.Any, T.Any]]])', _coconut.globals())  #30 (line in Coconut source)



def _dirs(*names):  #33 (line in Coconut source)
    return [reldir(name) for name in names]  #33 (line in Coconut source)



def _files(*names):  #36 (line in Coconut source)
    return [relfile(name) for name in names]  #36 (line in Coconut source)



def _relative(root: Path[Abs, Dir], found: _Found) -> _Found:  #39 (line in Coconut source)
    return tuple((sorted((run(makeRelative(root, path)) for path in paths)) for paths in found))  # type: ignore  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_relative)  #39 (line in Coconut source)


def _sorted(found: _Found) -> _Found:  # type: ignore  #43 (line in Coconut source)
    return tuple(map(sorted, found))  # type: ignore  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sorted)  # type: ignore  #43 (line in Coconut source)


@pytest.fixture  #46 (line in Coconut source)
@_coconut_tco  #47 (line in Coconut source)
def root(tmp_path):  #47 (line in Coconut source)
    return _coconut_tail_call_of(absdir)(os.path.realpath(tmp_path))  #47 (line in Coconut source)



@pytest.fixture  #50 (line in Coconut source)
def populated(root):  #51 (line in Coconut source)
    pdir = (_coconut_op_U3c_U2f_U3e)(root, reldir("pdir"))  #52 (line in Coconut source)
    run(ensureDir((_coconut_op_U3c_U2f_U3e)(pdir, reldir("b/c"))))  #53 (line in Coconut source)
    run(ensureDir((_coconut_op_U3c_U2f_U3e)(pdir, reldir("readonly-dir"))))  #54 (line in Coconut source)
    os.symlink("b", (_coconut_op_U3c_U2f_U3e)(pdir, relfile("a")))  #55 (line in Coconut source)
    consume(map(lambda name: open((_coconut_op_U3c_U2f_U3e)(pdir, relfile(name)), "w").close(), _all_files))  #56 (line in Coconut source)
    return pdir  #57 (line in Coconut source)



@pytest.fixture  #60 (line in Coconut source)
def cyclic(root):  #61 (line in Coconut source)
    pdir = (_coconut_op_U3c_U2f_U3e)(root, reldir("pdir"))  #62 (line in Coconut source)
    consume(map(lambda name: run(ensureDir((_coconut_op_U3c_U2f_U3e)(pdir, reldir(name)))), ["a", "c", "e/f"]))  #63 (line in Coconut source)
    os.symlink("../c", (_coconut_op_U3c_U2f_U3e)(pdir, relfile("a/b")))  #64 (line in Coconut source)
    os.symlink("../a", (_coconut_op_U3c_U2f_U3e)(pdir, relfile("c/d")))  #65 (line in Coconut source)
    os.symlink("../../e", (_coconut_op_U3c_U2f_U3e)(pdir, relfile("e/f/g")))  #66 (line in Coconut source)
    return pdir  #67 (line in Coconut source)



_all_files = ["b/c/three.txt", "b/two.txt", "one.txt", "readonly-dir/two.txt"]  #70 (line in Coconut source)
_structure = (_dirs("a", "b", "b/c", "readonly-dir"), _files(*_all_files))  #71 (line in Coconut source)
_top = (_dirs("a", "b", "readonly-dir"), _files("one.txt"))  #72 (line in Coconut source)


def test_listing(populated):  #75 (line in Coconut source)
    assert _relative(populated, run(listDir(populated))) == _top == _sorted(run(listDirRel(populated)))  #76 (line in Coconut source)
    assert _relative(populated, run(listDirRecur(populated))) == _structure  #77 (line in Coconut source)
    assert _sorted(run(listDirRecurRel(populated))) == _structure  #78 (line in Coconut source)



def test_walking_with_predicates(populated):  #81 (line in Coconut source)
    writer = lambda _, dirs, files: pure((  #82 (line in Coconut source)
        [d for d in dirs if dirname(d) != reldir("c")], [f for f in files if filename(f) != relfile("two.txt")]))  #83 (line in Coconut source)
    assert _relative(populated, run(walkDirAccum(nothing, writer, populated))) == (  #85 (line in Coconut source)
        _top[0], _files("a/c/three.txt", "b/c/three.txt", "one.txt"))  #86 (line in Coconut source)



def test_walk_finishes(populated):  #90 (line in Coconut source)
    handler = lambda path, _, _files: IO(lambda: WalkFinish() if dirname(path) == reldir("c") else WalkExclude([]))  #91 (line in Coconut source)
    dirs, _ = run(walkDirAccum(Just(handler), lambda _, dirs, files: pure((dirs, files)), populated))  #92 (line in Coconut source)
    assert reldir("c") in map(dirname, dirs)  #93 (line in Coconut source)



def test_walk_excludes(populated):  #96 (line in Coconut source)
    visited: T.List[T.Any] = []  #97 (line in Coconut source)
    handler = lambda path, dirs, _: IO(lambda: visited.append(path) or WalkExclude(  #98 (line in Coconut source)
        [d for d in dirs if dirname(d) != reldir("readonly-dir")]))  #99 (line in Coconut source)
    run(walkDir(handler, populated))  #101 (line in Coconut source)
    assert visited == [populated, (_coconut_op_U3c_U2f_U3e)(populated, reldir("readonly-dir"))]  #102 (line in Coconut source)



def test_walk_relative(root):  #105 (line in Coconut source)
    seen: T.List[T.Any] = []  #106 (line in Coconut source)
    run(walkDirRel(lambda path, dirs, files: IO(lambda: seen.append((path, dirs, files)) or WalkFinish()), root))  #107 (line in Coconut source)
    assert seen == [(reldir("."), [], []),]  #108 (line in Coconut source)



def test_cycles(cyclic):  #111 (line in Coconut source)
    found = run(walkDirAccum(nothing, lambda _, dirs, files: pure((dirs, files)), cyclic))  #112 (line in Coconut source)
    assert _relative(cyclic, found) == (  #113 (line in Coconut source)
        _dirs("a", "a/b", "a/b/d", "c", "c/d", "c/d/b", "e", "e/f", "e/f/g"), [])  #114 (line in Coconut source)



@pytest.mark.parametrize("copy, stays_writable", [(copyDirRecur, False), (copyDirRecur_, True)])  #118 (line in Coconut source)
def test_copying(populated, copy, stays_writable):  #119 (line in Coconut source)
    dest = (_coconut_op_U3c_U2f_U3e)(parent(populated), reldir("copied-dir"))  #120 (line in Coconut source)
    permissions = (setOwnerWritable)(False, run(getPermissions(populated)))  #121 (line in Coconut source)
    run(setPermissions(populated, permissions))  #122 (line in Coconut source)
    run(copy(populated, dest))  #123 (line in Coconut source)
    assert _relative(dest, run(listDirRecur(dest))) == _structure  #124 (line in Coconut source)
    assert os.readlink((_coconut_op_U3c_U2f_U3e)(dest, relfile("a"))) == "b"  #125 (line in Coconut source)
    copied = os.stat(dest).st_mode & 0o200  #126 (line in Coconut source)
    assert bool(copied) is stays_writable  #127 (line in Coconut source)
    run(setPermissions(populated, setOwnerWritable(True, permissions)))  #128 (line in Coconut source)
    run(setPermissions(dest, setOwnerWritable(True, permissions)))  #129 (line in Coconut source)
# (a root user can write to it either way, so this is only whether the two agree)
    assert writable(run(getPermissions(dest)))  #131 (line in Coconut source)



def test_find_file(populated):  #134 (line in Coconut source)
    file = relfile("one.txt")  #135 (line in Coconut source)
# (it's lazy)
    dirs = _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: [populated,], lambda: (raise_(ValueError()) for _ in range(1)))))  #137 (line in Coconut source)
    assert run(findFile(dirs, file)) == Just((_coconut_op_U3c_U2f_U3e)(populated, file))  #138 (line in Coconut source)
    two = relfile("two.txt")  #139 (line in Coconut source)
    assert run(findFiles([populated, (_coconut_op_U3c_U2f_U3e)(populated, reldir("b")), (_coconut_op_U3c_U2f_U3e)(populated, reldir("readonly-dir"))], two)) == [(_coconut_op_U3c_U2f_U3e)((_coconut_op_U3c_U2f_U3e)(  #140 (line in Coconut source)
        populated, reldir("b")), two), (_coconut_op_U3c_U2f_U3e)((_coconut_op_U3c_U2f_U3e)(populated, reldir("readonly-dir")), two)]  #141 (line in Coconut source)
    assert (asTypeOf)(run(findFile([populated,], two)), nothing) == nothing  #143 (line in Coconut source)



def raise_(err):  #146 (line in Coconut source)
    raise err  #147 (line in Coconut source)



def test_links(populated):  #150 (line in Coconut source)
    target, link = (_coconut_op_U3c_U2f_U3e)(populated, reldir("b")), (_coconut_op_U3c_U2f_U3e)(populated, reldir("link-b"))  #151 (line in Coconut source)
    run(createDirLink(target, link))  #152 (line in Coconut source)
    assert run(isSymlink(link)) and not run(isSymlink(target))  #153 (line in Coconut source)
    assert absdir(run(getSymlinkTarget(link))) == target  #154 (line in Coconut source)
    run(removeDirLink(link))  #155 (line in Coconut source)
    assert not run(doesDirExist(link)) and run(doesDirExist(target))  #156 (line in Coconut source)



def test_current_dir(root):  #159 (line in Coconut source)
    before = run(getCurrentDir)  #160 (line in Coconut source)
    assert before != root, _coconut_assert_msg('before != root', 'before', before, 'root', root)  #161 (line in Coconut source)
    run(setCurrentDir(root))  #162 (line in Coconut source)
    now = run(getCurrentDir)  #163 (line in Coconut source)
    run(setCurrentDir(before))  #164 (line in Coconut source)
    assert now == root, _coconut_assert_msg('now == root', 'now', now, 'root', root)  #165 (line in Coconut source)
    assert run(withCurrentDir(root, getCurrentDir)) == root  #166 (line in Coconut source)
    assert run(getCurrentDir) == before  #167 (line in Coconut source)



def test_places(root, monkeypatch):  #170 (line in Coconut source)
    consume(map(lambda name: monkeypatch.setenv(name, str(root)), [  #171 (line in Coconut source)
        "HOME", "TMPDIR", "XDG_DATA_HOME", "XDG_CONFIG_HOME", "XDG_CACHE_HOME"]))  #172 (line in Coconut source)
    assert run(getHomeDir) == run(getTempDir) == root  #174 (line in Coconut source)
    kinds = [XdgData(), XdgConfig(), XdgCache()]  #175 (line in Coconut source)
    assert [run(getXdgDir(kind)) for kind in kinds] == [root,] * 3  #176 (line in Coconut source)
    assert [run(getXdgDir(kind, Just(reldir("test")))) for kind in kinds] == [(_coconut_op_U3c_U2f_U3e)(root, reldir("test")),] * 3  #177 (line in Coconut source)



def test_resolving(root, populated):  #180 (line in Coconut source)
    assert run(resolveFile(root, "pdir/../x.txt")) == (_coconut_op_U3c_U2f_U3e)(root, relfile("x.txt"))  #181 (line in Coconut source)
    assert run(resolveDir(root, "./pdir/b/..")) == populated  #182 (line in Coconut source)
    here = run(getCurrentDir)  #183 (line in Coconut source)
    assert run(makeAbsolute(relfile("a/b"))) == (_coconut_op_U3c_U2f_U3e)(here, relfile("a/b")) == run(makeAbsolute(SomeRel(relfile("a/b"))))  #184 (line in Coconut source)
    assert run(makeAbsolute(SomeAbs(root))) == root  #185 (line in Coconut source)



def test_absence(root):  #188 (line in Coconut source)
    missing = (_coconut_op_U3c_U2f_U3e)(root, relfile("missing"))  #189 (line in Coconut source)
    assert (asTypeOf)(run(forgivingAbsence(getFileSize(missing))), nothing) == nothing  #190 (line in Coconut source)
    assert run(ignoringAbsence(removeFile(missing))) == ()  #191 (line in Coconut source)
    open(missing, "w").close()  #192 (line in Coconut source)
    assert run(forgivingAbsence(getFileSize(missing))) == Just(0)  #193 (line in Coconut source)



def test_temporary(root):  #196 (line in Coconut source)
    @do  #197 (line in Coconut source)
    async def writing(path: Path[Abs, T.Any], handle: T.Any) -> IO[(_coconut.typing.Tuple[Path[Abs, T.Any], int])]:  #198 (line in Coconut source)
        await hPutStr(handle, "hello")  #199 (line in Coconut source)
        await hClose(handle)  #200 (line in Coconut source)
        return (_coconut_op_U3e_U3e_U3e_U3d)(getFileSize(path), (lambda size: pure((path, size))))  #201 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(writing, None, lambda: {"Path": lambda: Path, "Abs": lambda: Abs, "T": lambda: T, "IO": lambda: IO, "_coconut": lambda: _coconut, "int": lambda: int})  #197 (line in Coconut source)


    path, size = run(withTempFile(root, "x.txt", writing))  #203 (line in Coconut source)
    assert size == 5 and parent(path) == root and not run(doesFileExist(path))  #204 (line in Coconut source)
    assert filename(path).path.startswith("x") and filename(path).path.endswith(".txt")  #205 (line in Coconut source)
    assert _coconut_star_pipe(run(withSystemTempDir("dir", lambda d: (_coconut_op_U3e_U3e_U3e_U3d)(doesDirExist(d), (lambda e: pure((e, d)))))),  #206 (line in Coconut source)
        (lambda existed, d: existed and not run(doesDirExist(d))))  #207 (line in Coconut source)
    opened, handle = run(openTempFile(root, "y"))  #209 (line in Coconut source)
    run(hClose(handle))  #210 (line in Coconut source)
    made = run(createTempDir(root, "z"))  #211 (line in Coconut source)
    assert run(doesFileExist(opened)) and run(doesDirExist(made))  #212 (line in Coconut source)
    run(copyFile(opened, (_coconut_op_U3c_U2f_U3e)(made, relfile("copy"))))  #213 (line in Coconut source)
    run(renameDir(made, (_coconut_op_U3c_U2f_U3e)(root, reldir("renamed"))))  #214 (line in Coconut source)
    assert run(doesFileExist((_coconut_op_U3c_U2f_U3e)(root, relfile("renamed/copy"))))  #215 (line in Coconut source)
    run(removeDirRecur((_coconut_op_U3c_U2f_U3e)(root, reldir("renamed"))))  #216 (line in Coconut source)
    assert not run(doesDirExist((_coconut_op_U3c_U2f_U3e)(root, reldir("renamed"))))  #217 (line in Coconut source)
