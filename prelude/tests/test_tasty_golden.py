#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa73d161c

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_tasty_golden.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Test.Tasty.Golden."""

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



import re  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)

import pytest  #6 (line in Coconut source)

from prelude import IO  #8 (line in Coconut source)
from prelude import Just  #8 (line in Coconut source)
from prelude import unIO  #8 (line in Coconut source)
from prelude.System.Environment import withArgs  #9 (line in Coconut source)
import prelude.Test.Tasty as Tasty  #10 (line in Coconut source)
import prelude.Test.Tasty.Golden as G  #11 (line in Coconut source)
from prelude.Test.Tasty.Golden.Internal import DeleteOutputFile  #12 (line in Coconut source)
from prelude.tests.helpers import raised  #13 (line in Coconut source)

if TYPE_CHECKING:  #15 (line in Coconut source)
    Tree = _coconut.TypeAliasType("Tree", 'Tasty.TestTree')  # type: _coconut.typing.TypeAlias  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    Tree = _coconut_type_alias('Tree', 'Tasty.TestTree', _coconut.globals())  #15 (line in Coconut source)



def run(capsys: T.Any, tree: Tree, *args: str) -> (_coconut.typing.Tuple[int, str]):  #18 (line in Coconut source)
    """The exit code of a test suite with one test, and what it says."""  #19 (line in Coconut source)
    exited = raised(lambda: unIO(withArgs(list(args), Tasty.defaultMain(tree))))  #20 (line in Coconut source)
    out = re.sub(r" +\(\d+\.\d\ds\)", "", capsys.readouterr().out)  #21 (line in Coconut source)
    return (T.cast(T.Any, exited).code or 0, out)  #22 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run)  #18 (line in Coconut source)


@_coconut_tco  #25 (line in Coconut source)
def writing(path: T.Any, text: str) -> IO[T.Any]:  #25 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #25 (line in Coconut source)
        lambda: path.write_bytes(text.encode()))  #26 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writing)  #25 (line in Coconut source)


diff = lambda ref, new: ["diff", "-u", "--label", "golden", "--label", "new", ref, new]  #30 (line in Coconut source)


def check(capsys: T.Any, tree: Tree, args: _coconut.typing.Sequence[str], code: int, *words: str) -> None:  #33 (line in Coconut source)
    """That the test ends like this, and says all of these."""  #34 (line in Coconut source)
    exited, out = run(capsys, tree, *args)  #35 (line in Coconut source)
    assert exited == code and [word for word in words if word not in out] == [], out  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(check)  #33 (line in Coconut source)


def test_file(capsys: T.Any, tmp_path: T.Any) -> None:  #39 (line in Coconut source)
    golden, actual = tmp_path / "inside" / "x.golden", tmp_path / "x.actual"  #40 (line in Coconut source)
    test = lambda text: G.goldenVsFile(  #41 (line in Coconut source)
        "file", str(golden), str(actual), writing(actual, text))  #42 (line in Coconut source)
    check(  #44 (line in Coconut source)
        capsys,  #45 (line in Coconut source)
        test("a\r\n"),  #46 (line in Coconut source)
        ["--no-create",],  #47 (line in Coconut source)
        1,  #48 (line in Coconut source)
        "Golden file does not exist; --no-create flag specified")  #49 (line in Coconut source)
    assert not golden.exists()  #51 (line in Coconut source)
    check(capsys, test("a\r\n"), [], 0, "Golden file did not exist; created")  #52 (line in Coconut source)
    assert golden.read_bytes() == b"a\r\n"  #53 (line in Coconut source)
    check(capsys, test("a\r\n"), ["--delete-output", "onpass"], 0)  #54 (line in Coconut source)
    assert not actual.exists()  #55 (line in Coconut source)
    check(  #56 (line in Coconut source)
        capsys,  #57 (line in Coconut source)
        test("b"),  #58 (line in Coconut source)
        ["--delete-output", "OnPass"],  #59 (line in Coconut source)
        1,  #60 (line in Coconut source)
        f"Files '{golden}' and '{actual}' differ")  #61 (line in Coconut source)
    assert actual.exists()  #63 (line in Coconut source)
    check(capsys, test("b"), ["--delete-output", "always"], 1)  #64 (line in Coconut source)
    assert not actual.exists()  #65 (line in Coconut source)
    check(capsys, test("b"), ["--accept",], 0, "Accepted the new version")  #66 (line in Coconut source)
    assert golden.read_bytes() == b"b"  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_file)  #39 (line in Coconut source)


def test_string(capsys: T.Any, tmp_path: T.Any) -> None:  #70 (line in Coconut source)
    golden = tmp_path / "x.golden"  #71 (line in Coconut source)
    golden.write_text("é", encoding="utf-8")  #72 (line in Coconut source)
    test = lambda text: G.goldenVsString("string", str(golden), IO.__pure__(text))  #73 (line in Coconut source)
    check(capsys, test("é"), [], 0)  #74 (line in Coconut source)
    check(capsys, test("é".encode()), [], 0)  #75 (line in Coconut source)
    check(  #76 (line in Coconut source)
        capsys, test("e"), [], 1, f"Test output was different from '{golden}'. It was:")  #77 (line in Coconut source)
    check(  #79 (line in Coconut source)
        capsys,  #80 (line in Coconut source)
        test("abcdefgh"),  #81 (line in Coconut source)
        ["--size-cutoff", "5"],  #82 (line in Coconut source)
        1,  #83 (line in Coconut source)
        "abcde<truncated>",  #84 (line in Coconut source)
        "increase --size-cutoff")  #85 (line in Coconut source)
    failing: IO[str] = IO(lambda: str(1 // 0))  #87 (line in Coconut source)
    check(  #88 (line in Coconut source)
        capsys,  #89 (line in Coconut source)
        G.goldenVsString("fails", str(golden), failing),  #90 (line in Coconut source)
        ["--accept",],  #91 (line in Coconut source)
        1,  #92 (line in Coconut source)
        "division")  #93 (line in Coconut source)
    assert golden.read_text(encoding="utf-8") == "é"  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_string)  #70 (line in Coconut source)


def test_diffs(capsys: T.Any, tmp_path: T.Any) -> None:  #98 (line in Coconut source)
    golden, actual = tmp_path / "x.golden", tmp_path / "x.actual"  #99 (line in Coconut source)
    in_file = lambda text: G.goldenVsFileDiff(  #100 (line in Coconut source)
        "file", diff, str(golden), str(actual), writing(actual, text))  #101 (line in Coconut source)
    check(capsys, in_file("a\nb\n"), [], 0, "did not exist; created")  #103 (line in Coconut source)
    assert golden.read_text() == "a\nb\n"  #104 (line in Coconut source)
    check(capsys, in_file("a\nb\n"), [], 0)  #105 (line in Coconut source)
    check(capsys, in_file("a\nc\n"), [], 1, "-b", "+c")  #106 (line in Coconut source)
    in_string = lambda text: G.goldenVsStringDiff(  #107 (line in Coconut source)
        "string", diff, str(golden), IO.__pure__(text))  #108 (line in Coconut source)
    check(capsys, in_string("a\nb\n"), [], 0)  #110 (line in Coconut source)
    check(  #111 (line in Coconut source)
        capsys,  #112 (line in Coconut source)
        in_string("a\nc\n"), [],  #113 (line in Coconut source)
        1,  #115 (line in Coconut source)
        "Test output was different from",  #116 (line in Coconut source)
        "Output of ['diff', '-u'",  #117 (line in Coconut source)
        "+c")  #118 (line in Coconut source)
    check(capsys, in_string("a\nc\n"), ["--accept",], 0)  #120 (line in Coconut source)
    assert golden.read_text() == "a\nc\n"  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_diffs)  #98 (line in Coconut source)


def test_any_value(capsys: T.Any) -> None:  #124 (line in Coconut source)
    seen: T.List[int] = []  #125 (line in Coconut source)

    @_coconut_tco  #127 (line in Coconut source)
    def tested(golden: IO[int]) -> Tree:  #127 (line in Coconut source)
        return _coconut_tail_call_of(G.goldenTest)(  #127 (line in Coconut source)
            "number",  #128 (line in Coconut source)
            golden,  #129 (line in Coconut source)
            IO.__pure__(3),  #130 (line in Coconut source)
            lambda x, y: IO.__pure__(Just(f"{x} isn't {y}")),  #131 (line in Coconut source)
            lambda x: IO(lambda: seen.append(x)))  #132 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(tested, None, lambda: {"IO": lambda: IO, "int": lambda: int, "Tree": lambda: Tree})  #127 (line in Coconut source)


    check(capsys, tested(IO.__pure__(2)), [], 1, "2 isn't 3")  #135 (line in Coconut source)
    assert seen == []  #136 (line in Coconut source)
    # (whatever is wrong with the golden value, unless it's the file system)
    check(capsys, tested(IO(lambda: 1 // 0)), [], 0, "Was failing with exception")  #138 (line in Coconut source)
    assert seen == [3,]  #139 (line in Coconut source)

    def denied() -> T.Any:  #141 (line in Coconut source)
        raise PermissionError("no")  #142 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(denied, None, lambda: {"T": lambda: T})  #141 (line in Coconut source)


    check(capsys, tested(IO(denied)), [], 1)  #144 (line in Coconut source)
    assert seen == [3,]  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_any_value)  #124 (line in Coconut source)


def test_find(tmp_path: T.Any) -> None:  #148 (line in Coconut source)
    (tmp_path / "d1" / "d2").mkdir(parents=True)  #149 (line in Coconut source)
    consume(map(  #150 (line in Coconut source)
        lambda name: (tmp_path / name).touch(),  #151 (line in Coconut source)
        ("f1.c", "f2.h", "f2.exe", "d1/g1.c", "d1/d2/h1.c", "d1/d2/h1.exe", "d1/d2/h1")))  #152 (line in Coconut source)
    assert unIO(G.findByExtension([".c", ".h"], str(tmp_path))) == [  #154 (line in Coconut source)
        f"{tmp_path}/{name}" for name in ("d1/d2/h1.c", "d1/g1.c", "f1.c", "f2.h")]  #155 (line in Coconut source)
    unIO(G.writeBinaryFile(str(tmp_path / "x"), "a\n\xff"))  #157 (line in Coconut source)
    assert (tmp_path / "x").read_bytes() == b"a\n\xff"  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_find)  #148 (line in Coconut source)


@pytest.mark.parametrize(  #161 (line in Coconut source)
    "text, expected",  #162 (line in Coconut source)
    [("never", G.Never()), ("ONPASS", G.OnPass()), ("always", G.Always())])  #163 (line in Coconut source)
def test_options(text: str, expected: T.Any) -> None:  #165 (line in Coconut source)
    assert T.cast(T.Any, DeleteOutputFile).__parseValue__(text) == Just(expected)  #166 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_options)  #161 (line in Coconut source)
