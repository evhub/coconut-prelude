#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe0b6dd01

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/tests/test_filemanip.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for System.FilePath.Find, .GlobPattern, and .Manip (the filemanip package)."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



import os  #3 (line in Coconut source)
import stat  #4 (line in Coconut source)
if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.io import IO  #7 (line in Coconut source)
from prelude.base.io import ioError  #7 (line in Coconut source)
from prelude.base.io import unIO  #7 (line in Coconut source)
from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.System.FilePath.Find import _coconut_op_U7e_U7e_U3f  #9 (line in Coconut source)
from prelude.System.FilePath.Find import _coconut_op_U2f_U7e_U3f  #9 (line in Coconut source)
from prelude.System.FilePath.Find import _coconut_op_U3d_U3d_U3f  #9 (line in Coconut source)
from prelude.System.FilePath.Find import _coconut_op_U2f_U3d_U3f  #9 (line in Coconut source)
from prelude.System.FilePath.Find import _coconut_op_U3e_U3f  #9 (line in Coconut source)
from prelude.System.FilePath.Find import _coconut_op_U3c_U3f  #9 (line in Coconut source)
from prelude.System.FilePath.Find import _coconut_op_U3e_U3d_U3f  #9 (line in Coconut source)
from prelude.System.FilePath.Find import _coconut_op_U3c_U3d_U3f  #9 (line in Coconut source)
from prelude.System.FilePath.Find import _coconut_op_U2e_U26_U2e_U3f  #9 (line in Coconut source)
from prelude.System.FilePath.Find import _coconut_op_U26_U26_U3f  #9 (line in Coconut source)
from prelude.System.FilePath.Find import _coconut_op_U7c_U7c_U3f  #9 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.System.FilePath.Find")  # NOQA (all of it is tested)  #13 (line in Coconut source)
from prelude.System.FilePath.Find import *  # NOQA (all of it is tested)  #13 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #13 (line in Coconut source)
from prelude.System.FilePath.GlobPattern import _coconut_op_U7e_U7e  #14 (line in Coconut source)
from prelude.System.FilePath.GlobPattern import _coconut_op_U2f_U7e  #14 (line in Coconut source)
from prelude.System.FilePath.GlobPattern import namesMatching  #14 (line in Coconut source)
from prelude.System.FilePath.Manip import modifyInPlace  #15 (line in Coconut source)
from prelude.System.FilePath.Manip import modifyWith  #15 (line in Coconut source)
from prelude.System.FilePath.Manip import modifyWithBackup  #15 (line in Coconut source)
from prelude.System.FilePath.Manip import renameWith  #15 (line in Coconut source)
from prelude.tests.helpers import posix  #21 (line in Coconut source)
from prelude.tests.helpers import raised  #21 (line in Coconut source)


@_coconut_tco  #24 (line in Coconut source)
def _files(tmp_path: T.Any) -> str:  #24 (line in Coconut source)
    """A directory with some files in it."""  #25 (line in Coconut source)
    (tmp_path / "src" / "deep").mkdir(parents=True)  #26 (line in Coconut source)
    (tmp_path / "docs").mkdir()  #27 (line in Coconut source)
    consume(  #28 (line in Coconut source)
        ((tmp_path / name).write_text(content, encoding="utf-8")  #29 (line in Coconut source)
        for name, content in (  #30 (line in Coconut source)
            ("README.md", "read me"), ("src/a.coco", "a" * 10), ("src/b.py", "b" * 20),  #31 (line in Coconut source)
            ("src/deep/c.coco", "c" * 30), ("docs/.hidden", ""))))  #32 (line in Coconut source)
    return _coconut_tail_call_of(str)(tmp_path)  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_files)  #24 (line in Coconut source)


def _in(root: str, paths: _coconut.typing.Iterable[str]) -> T.List[str]:  #38 (line in Coconut source)
    return [posix(os.path.relpath(p, root)) for p in paths]  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in)  #38 (line in Coconut source)


def test_glob_patterns() -> None:  #43 (line in Coconut source)
    assert (_coconut_op_U7e_U7e)("main.coco", "*.coco") and (_coconut_op_U2f_U7e)("src/main.coco", "*.coco")  #44 (line in Coconut source)
    assert (_coconut_op_U7e_U7e)("src/main.coco", "**.coco") and (_coconut_op_U7e_U7e)("src/main.coco", "src/*.coco")  #45 (line in Coconut source)
    assert (_coconut_op_U7e_U7e)("main.py", "*.(py|coco)") and (_coconut_op_U2f_U7e)("main.rb", "*.(py|coco)")  #46 (line in Coconut source)
    assert (_coconut_op_U7e_U7e)("a1", "[a-c][!a-z]") and (_coconut_op_U2f_U7e)("d1", "[a-c]?") and (_coconut_op_U2f_U7e)("ab", "a[!a-z]")  #47 (line in Coconut source)
    assert (_coconut_op_U7e_U7e)("-", "[a-]") and (_coconut_op_U7e_U7e)(".", "[.]") and (_coconut_op_U2f_U7e)("x", "[.]")  #48 (line in Coconut source)
    assert ((_coconut_op_U7e_U7e)(  #49 (line in Coconut source)
        "a*b", r"a\*b")  #50 (line in Coconut source)
        and (_coconut_op_U2f_U7e)("axb", r"a\*b")  #51 (line in Coconut source)
        and (_coconut_op_U7e_U7e)("a]", r"a[\]]")  #52 (line in Coconut source)
        and (_coconut_op_U7e_U7e)("a)|", r"a(\)\||x)"))  #53 (line in Coconut source)
    assert (_coconut_op_U7e_U7e)("", "*") and (_coconut_op_U2f_U7e)("", "?") and (_coconut_op_U7e_U7e)("a\nb", "a?b") and (_coconut_op_U2f_U7e)("x", "[]")  #55 (line in Coconut source)
    assert (_coconut_op_U7e_U7e)("a.b", "a.b") and (_coconut_op_U2f_U7e)("axb", "a.b")  #56 (line in Coconut source)
    assert (  #57 (line in Coconut source)
        [type(raised(lambda: (_coconut_op_U7e_U7e)("x", bad))) for bad in ("[a", "(a", "a\\")]  #58 (line in Coconut source)
        == [ValueError,] * 3)  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_glob_patterns)  #43 (line in Coconut source)


def test_names_matching(tmp_path: T.Any) -> None:  #63 (line in Coconut source)
    root = _files(tmp_path)  #64 (line in Coconut source)
    found = lambda pattern: _in(  #65 (line in Coconut source)
        root, unIO(namesMatching(os.path.join(root, *pattern.split("/")))))  #66 (line in Coconut source)
    assert found("src/*") == ["src/a.coco", "src/b.py", "src/deep"]  #68 (line in Coconut source)
    assert found("*/*.coco") == ["src/a.coco",] and found("*/a.coco") == ["src/a.coco",]  #69 (line in Coconut source)
    assert found("docs/*") == [] and found("docs/.*") == ["docs/.hidden",]  #70 (line in Coconut source)
    assert found("README.md") == ["README.md",] and found("nothing") == [] == found(  #71 (line in Coconut source)
        "no*/x")  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_names_matching)  #63 (line in Coconut source)


def test_find(tmp_path: T.Any) -> None:  #76 (line in Coconut source)
    root = _files(tmp_path)  #77 (line in Coconut source)
    @_coconut_tco  #78 (line in Coconut source)
    def _coconut_lambda_0(pred, recurse=always):  #78 (line in Coconut source)
        return _coconut_tail_call_of(_in)(root, unIO(find(recurse, pred, root)))  #78 (line in Coconut source)

    found = _coconut_lambda_0  #78 (line in Coconut source)
    assert found(always) == [  #79 (line in Coconut source)
        ".",  #80 (line in Coconut source)
        "README.md",  #81 (line in Coconut source)
        "docs",  #82 (line in Coconut source)
        "docs/.hidden",  #83 (line in Coconut source)
        "src",  #84 (line in Coconut source)
        "src/a.coco",  #85 (line in Coconut source)
        "src/b.py",  #86 (line in Coconut source)
        "src/deep",  #87 (line in Coconut source)
        "src/deep/c.coco"]  #88 (line in Coconut source)
    assert found((_coconut_op_U3d_U3d_U3f)(extension, ".coco")) == ["src/a.coco", "src/deep/c.coco"]  #90 (line in Coconut source)
    assert found((_coconut_op_U26_U26_U3f)(((_coconut_op_U3d_U3d_U3f)(extension, ".coco")), ((_coconut_op_U3e_U3f)(fileSize, 10)))) == ["src/deep/c.coco",]  #91 (line in Coconut source)
    assert found((_coconut_op_U7c_U7c_U3f)(((_coconut_op_U7e_U7e_U3f)(fileName, "*.py")), ((_coconut_op_U3e_U3d_U3f)(depth, 3)))) == [  #92 (line in Coconut source)
        "src/b.py",  #93 (line in Coconut source)
        "src/deep/c.coco"]  #94 (line in Coconut source)
    assert found((_coconut_op_U3d_U3d_U3f)(fileType, RegularFile()), (_coconut_op_U3c_U3f)(depth, 1)) == ["README.md",]  #96 (line in Coconut source)
    assert found((_coconut_op_U26_U26_U3f)(((_coconut_op_U3d_U3d_U3f)(fileType, Directory())), (contains("c.coco")))) == ["src/deep",]  #97 (line in Coconut source)
    assert found((_coconut_op_U26_U26_U3f)(((_coconut_op_U2f_U3d_U3f)(fileType, Directory())), ((_coconut_op_U2f_U7e_U3f)(fileName, "*.*"))), (_coconut_op_U3c_U3d_U3f)(depth, 0)) == []  #98 (line in Coconut source)
    assert (  #99 (line in Coconut source)
        (list)(  #102 (line in Coconut source)
        (filter)(((lambda _coconut_obj: _coconut_obj.endswith(".py")) if TYPE_CHECKING else _coconut.operator.methodcaller("endswith", ".py")),  #101 (line in Coconut source)
        found((_coconut_op_U3d_U3d_U3f)(((_coconut_op_U2e_U26_U2e_U3f)(fileSize, 16)), 16), (_coconut_op_U2f_U3d_U3f)(fileName, "deep"))))  #100 (line in Coconut source)
        == ["src/b.py",])  #103 (line in Coconut source)
    # a clause is a monad:
    longer = fileName.__bind__(lambda name: fileSize.__fmap__(lambda size: size > len(name)))  #106 (line in Coconut source)
    assert found((_coconut_op_U26_U26_U3f)(longer, ((_coconut_op_U3d_U3d_U3f)(fileType, RegularFile())))) == [  #107 (line in Coconut source)
        "src/a.coco",  #108 (line in Coconut source)
        "src/b.py",  #109 (line in Coconut source)
        "src/deep/c.coco"]  #110 (line in Coconut source)
    assert found(always.__pure__(False)) == []  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_find)  #76 (line in Coconut source)


def test_fold(tmp_path: T.Any) -> None:  #115 (line in Coconut source)
    root = _files(tmp_path)  #116 (line in Coconut source)
    total = lambda acc, info: acc + evalClause(fileSize, info) * (  #117 (line in Coconut source)
        evalClause(fileType, info) == RegularFile())  #118 (line in Coconut source)
    assert unIO(fold(always, total, 0, root)) == 67  #120 (line in Coconut source)
    depths = lambda acc, info: [*acc, info.infoDepth]  #121 (line in Coconut source)
    assert unIO(fold(always, depths, [], root)) == [0, 1, 1, 2, 1, 2, 2, 2, 3]  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_fold)  #115 (line in Coconut source)


def test_find_errors(tmp_path: T.Any, capsys: T.Any) -> None:  #125 (line in Coconut source)
    missing = str(tmp_path / "missing")  #126 (line in Coconut source)
    assert unIO(find(always, always, missing)) == []  #127 (line in Coconut source)
    assert capsys.readouterr().err.startswith(missing + ": ")  #128 (line in Coconut source)
    handler = lambda path, exc: IO.__pure__([type(exc).__name__,])  #129 (line in Coconut source)
    assert unIO(findWithHandler(handler, always, always, missing)) == [  #130 (line in Coconut source)
        "FileNotFoundError",]  #131 (line in Coconut source)
    assert unIO(fold(always, lambda acc, _: acc + 1, 0, missing)) == 0  #133 (line in Coconut source)
    assert "missing" in capsys.readouterr().err  #134 (line in Coconut source)
    keep = lambda path, acc, exc: IO.__pure__(acc + [path,])  #135 (line in Coconut source)
    assert unIO(foldWithHandler(keep, always, lambda acc, _: acc, ["start",], missing)) == [  #136 (line in Coconut source)
        "start",  #137 (line in Coconut source)
        missing]  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_find_errors)  #125 (line in Coconut source)


def test_status(tmp_path: T.Any) -> None:  #142 (line in Coconut source)
    path = tmp_path / "file.tar.gz"  #143 (line in Coconut source)
    path.write_bytes(b"12345")  #144 (line in Coconut source)
    status = os.lstat(path)  #145 (line in Coconut source)
    info = FileInfo(str(path), 2, status)  #146 (line in Coconut source)
    of = _coconut_complex_partial(evalClause, {1: info}, 2, ())  #147 (line in Coconut source)
    assert (of(filePath), of(depth), of(fileInfo), of(fileStatus)) == (  #148 (line in Coconut source)
        str(path),  #149 (line in Coconut source)
        2,  #150 (line in Coconut source)
        info,  #151 (line in Coconut source)
        status)  #152 (line in Coconut source)
    assert (of(extension), of(fileName), of(directory)) == (  #154 (line in Coconut source)
        ".gz",  #155 (line in Coconut source)
        "file.tar.gz",  #156 (line in Coconut source)
        str(tmp_path))  #157 (line in Coconut source)
    assert (  #159 (line in Coconut source)
        of(canonicalPath) == os.path.realpath(path)  #160 (line in Coconut source)
        and of(canonicalName) == "file.tar.gz")  #161 (line in Coconut source)
    assert [of(c) for c in (deviceID, fileID, fileOwner, fileGroup, fileSize, linkCount, fileMode)] == [  #163 (line in Coconut source)
        status.st_dev, status.st_ino, status.st_uid, status.st_gid, 5, 1, status.st_mode]  #164 (line in Coconut source)
    assert [of(c) for c in (accessTime, modificationTime, statusChangeTime)] == [  #166 (line in Coconut source)
        status.st_atime, status.st_mtime, status.st_ctime]  #167 (line in Coconut source)
    assert of(specialDeviceID) == getattr(status, "st_rdev", 0)  #169 (line in Coconut source)
    assert of(filePerms) == stat.S_IMODE(status.st_mode) & 0o777  #170 (line in Coconut source)
    assert of(anyPerms(0o400)) and not of(anyPerms(0))  #171 (line in Coconut source)
    assert of(readLink) == nothing == of(followStatus)  #172 (line in Coconut source)
    assert of(liftOp((_coconut.operator.add), depth, 1)) == 3  #173 (line in Coconut source)
    modes = [  #174 (line in Coconut source)
        stat.S_IFBLK,  #175 (line in Coconut source)
        stat.S_IFCHR,  #176 (line in Coconut source)
        stat.S_IFIFO,  #177 (line in Coconut source)
        stat.S_IFREG,  #178 (line in Coconut source)
        stat.S_IFDIR,  #179 (line in Coconut source)
        stat.S_IFLNK,  #180 (line in Coconut source)
        stat.S_IFSOCK,  #181 (line in Coconut source)
        0]  #182 (line in Coconut source)
    assert [statusType(os.stat_result((mode, *[0,] * 9))) for mode in modes] == [  #184 (line in Coconut source)
        BlockDevice(),  #185 (line in Coconut source)
        CharacterDevice(),  #186 (line in Coconut source)
        NamedPipe(),  #187 (line in Coconut source)
        RegularFile(),  #188 (line in Coconut source)
        Directory(),  #189 (line in Coconut source)
        SymbolicLink(),  #190 (line in Coconut source)
        Socket(), Unknown()]  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_status)  #142 (line in Coconut source)


def test_links(tmp_path: T.Any) -> None:  #195 (line in Coconut source)
    root = _files(tmp_path)  #196 (line in Coconut source)
    links = [("link", "README.md"), ("broken", "nowhere")]  #197 (line in Coconut source)
    consume((os.symlink(to, os.path.join(root, name)) for name, to in links))  #198 (line in Coconut source)
    found = unIO(find((_coconut_op_U3c_U3f)(depth, 1), (_coconut_op_U3d_U3d_U3f)(fileType, SymbolicLink()), root))  #199 (line in Coconut source)
    assert _in(root, found) == ["broken", "link"]  #200 (line in Coconut source)
    broken, link = [FileInfo(path, 1, os.lstat(path)) for path in found]  #201 (line in Coconut source)
    assert (evalClause(readLink, link), evalClause(readLink, broken)) == (  #202 (line in Coconut source)
        Just("README.md"),  #203 (line in Coconut source)
        Just("nowhere"))  #204 (line in Coconut source)
    assert evalClause(followStatus, link).__fmap__(((lambda _coconut_obj: _coconut_obj.st_size) if TYPE_CHECKING else _coconut.operator.attrgetter("st_size"))) == Just(7)  #206 (line in Coconut source)
    assert evalClause(followStatus, broken) == nothing  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_links)  #195 (line in Coconut source)


def test_manip(tmp_path: T.Any) -> None:  #210 (line in Coconut source)
    path = tmp_path / "notes.txt"  #211 (line in Coconut source)
    path.write_bytes("colour é\r\n".encode())  #212 (line in Coconut source)
    os.chmod(path, 0o600)  #213 (line in Coconut source)
    mode = os.stat(path).st_mode  #214 (line in Coconut source)
    unIO(modifyInPlace(str, ((lambda _coconut_obj: _coconut_obj.replace("colour", "color")) if TYPE_CHECKING else _coconut.operator.methodcaller("replace", "colour", "color")), str(path)))  #215 (line in Coconut source)
    assert path.read_bytes() == "color é\r\n".encode() and os.stat(path).st_mode == mode  #216 (line in Coconut source)
    unIO(modifyWithBackup((_coconut_complex_partial(_coconut.operator.add, {1: ".bak"}, 2, ())), bytes, ((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper")), str(path)))  #217 (line in Coconut source)
    assert path.read_bytes() == "COLOR é\r\n".encode()  #218 (line in Coconut source)
    assert (tmp_path / "notes.txt.bak").read_bytes() == "color é\r\n".encode()  #219 (line in Coconut source)
    unIO(renameWith((_coconut_complex_partial(_coconut.operator.add, {1: "2"}, 2, ())), str(path)))  #220 (line in Coconut source)
    assert sorted(os.listdir(tmp_path)) == ["notes.txt.bak", "notes.txt2"]  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_manip)  #210 (line in Coconut source)


def test_manip_errors(tmp_path: T.Any) -> None:  #224 (line in Coconut source)
    path = tmp_path / "file"  #225 (line in Coconut source)
    path.write_text("text", encoding="utf-8")  #226 (line in Coconut source)
    failing: T.Any = modifyWith(  #227 (line in Coconut source)
        lambda old, new: ioError(OSError("no")), str, ((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper")), str(path))  #228 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(failing)), OSError)  #230 (line in Coconut source)
    assert (  #231 (line in Coconut source)
        (isinstance)(raised(lambda: unIO(modifyInPlace(str, _coconut.operator.itemgetter((10)), str(path)))), IndexError))  #232 (line in Coconut source)
    not_text: T.Any = int  #234 (line in Coconut source)
    assert (  #235 (line in Coconut source)
        (isinstance)(  #237 (line in Coconut source)
        raised(lambda: unIO(modifyInPlace(not_text, ident, str(path)))),  #236 (line in Coconut source)
        TypeError))  #237 (line in Coconut source)
    # nothing changed, and nothing was left behind:
    assert (path.read_text(encoding="utf-8"), os.listdir(tmp_path)) == ("text", ["file",])  #240 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_manip_errors)  #224 (line in Coconut source)
