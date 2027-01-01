#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x28a5cacc

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/tests/test_glob.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for System.FilePath.Glob: most of these are from the Glob package's own tests."""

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
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)
from pathlib import Path  #5 (line in Coconut source)

from prelude import IO  #7 (line in Coconut source)
from prelude import Just  #7 (line in Coconut source)
from prelude import Left  #7 (line in Coconut source)
from prelude import Nothing  #7 (line in Coconut source)
from prelude import nothing  #7 (line in Coconut source)
from prelude import read  #7 (line in Coconut source)
from prelude import show  #7 (line in Coconut source)
from prelude import unIO  #7 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #8 (line in Coconut source)
from prelude.System.FilePath.Glob import CompOptions  #9 (line in Coconut source)
from prelude.System.FilePath.Glob import GlobOptions  #9 (line in Coconut source)
from prelude.System.FilePath.Glob import MatchOptions  #9 (line in Coconut source)
from prelude.System.FilePath.Glob import commonDirectory  #9 (line in Coconut source)
from prelude.System.FilePath.Glob import compile  #9 (line in Coconut source)
from prelude.System.FilePath.Glob import compileWith  #9 (line in Coconut source)
from prelude.System.FilePath.Glob import compPosix  #9 (line in Coconut source)
from prelude.System.FilePath.Glob import decompile  #9 (line in Coconut source)
from prelude.System.FilePath.Glob import glob  #9 (line in Coconut source)
from prelude.System.FilePath.Glob import globDir  #9 (line in Coconut source)
from prelude.System.FilePath.Glob import globDir1  #9 (line in Coconut source)
from prelude.System.FilePath.Glob import globDirWith  #9 (line in Coconut source)
from prelude.System.FilePath.Glob import isLiteral  #9 (line in Coconut source)
from prelude.System.FilePath.Glob import match  #9 (line in Coconut source)
from prelude.System.FilePath.Glob import matchDefault  #9 (line in Coconut source)
from prelude.System.FilePath.Glob import matchWith  #9 (line in Coconut source)
from prelude.System.FilePath.Glob import simplify  #9 (line in Coconut source)
from prelude.System.FilePath.Glob import tryCompileWith  #9 (line in Coconut source)
from prelude.System.FilePath.Glob.Primitive import charRange  #29 (line in Coconut source)
from prelude.System.FilePath.Glob.Primitive import literal  #29 (line in Coconut source)
from prelude.System.FilePath.Glob.Primitive import numberRange  #29 (line in Coconut source)
from prelude.System.FilePath.Glob.Primitive import recursiveWildcard  #29 (line in Coconut source)
from prelude.System.FilePath.Glob.Primitive import singleWildcard  #29 (line in Coconut source)
from prelude.System.FilePath.Glob.Primitive import wildcard  #29 (line in Coconut source)
from prelude.tests.helpers import native  #32 (line in Coconut source)
from prelude.tests.helpers import posix  #32 (line in Coconut source)


MATCHES = """
* | ; ** | ; asdf|asdf ; a*f|asdf ; a??f|asdf ; *|asdf ; a*bc|aXbaXbc ; a**bc|aXbaXbc ; foo/bar.*|foo/bar.baz
foo/*.baz|foo/bar.baz ; **/*.baz|foo/bar.baz ; **/*|foo/bar.baz ; **/*|foo/bar/baz ; */*.baz|foo/bar.baz
*/*|foo/bar.baz ; .*.foo|.bar.foo ; .*bar.foo|.bar.foo ; foo.[ch]|foo.c ; foo.[ch]|foo.h ; foo.[c-h]|foo.c
foo.[c-h]|foo.e ; foo.[c-h]|foo.f ; foo.[c-h]|foo.h ; <->3foo|123foo ; <10-15>3foo|123foo ; <0-5>23foo|123foo
<94-200>foo|123foo ; foo[,-0]bar|foo.bar ; []x]|] ; []x]|x ; <0-1>|00 ; <0-1>|01 ; <1-1>|01 ; []-b]|] ; []-b]|b
[]-b]|a ; []-]|] ; []-]|- ; [#-[]|& ; a[^x]|a. ; a[.]|a. ; .//a|a ; .//a|./a ; .*/a|./a ; .*/a|../a ; .*/a|.foo/a
.**/a|.foo/a ; f**/a|foo/a ; f**/|f/ ; f**/|f/// ; f**/x|f///x ; f/|f/// ; f/x|f///x ; []|[] ; [!]|[!] ; [^]|[^]
[abc|[abc ; <abc|<abc ; <1-|<1- ; [^-~]|x ; //|// ; .//|.// ; ?|.//a ; <0-0><1-1>|01 ; <0-1><0-1>|00
a/**/.d|a/b/c/.d ; a/**/.c/d|a/b/.c/d ; a/**/.c/.d|a/b/.c/.d ; a/**/.d/.e|a/b/c/.d/.e ; [[:upper:]_]|_
[[:upper:]_]|Q ; [[:foo]|: ; <7->|100000000000000000000 ; *.[!ch]|a.x
"""  #46 (line in Coconut source)

MISMATCHES = """
a*b|aXc ; *bar.*|foo/bar.baz ; *.baz|foo/bar.baz ; foo*|foo/bar.baz ; foo?bar.baz|foo/bar.baz ; */*|foo/bar/baz
*.foo|.bar.foo ; *.bar.foo|.bar.foo ; ?bar.foo|.bar.foo ; foo.[ch]|foo.a ; foo.[ch]|foo.d ; foo.[c-h]|foo.b
foo.[c-h]|foo.i ; [.]x|.x ; foo[/]bar|foo/bar ; foo[,-0]bar|foo/bar ; [b-a]|a ; <4-3>|3 ; []-b]|- ; [^x]|/ ; [/]|/
.//a|/a ; .**/a|../a ; .**/a|./a ; .**/a|a ; [^-~]|X ; [^^-~]|x ; [^-]|- ; <-><->|1 ; a/**/d|a/.b/c/d
a/**/d|a/b/.c/d ; [[:digit:]]|x ; <7->|6 ; <-7>|8
"""  #54 (line in Coconut source)


def _cases(text: str) -> T.List[(_coconut.typing.Tuple[str, str])]:  #57 (line in Coconut source)
    return [(pattern.strip(), path.strip())  #58 (line in Coconut source)
        for case_ in text.strip().replace("\n", ";").split(";") for pattern,  #59 (line in Coconut source)
        path in [case_.split("|"),]]  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cases)  #57 (line in Coconut source)


def test_match() -> None:  #64 (line in Coconut source)
    assert [c for c in _cases(MATCHES) if not match(*c)] == []  #65 (line in Coconut source)
    assert [c for c in _cases(MISMATCHES) if match(*c)] == []  #66 (line in Coconut source)
    assert matchWith(MatchOptions(ignoreCase=True), "[@-[]", "a")  #67 (line in Coconut source)
    assert matchWith(MatchOptions(ignoreCase=True), "*.TXT", "Read.txt")  #68 (line in Coconut source)
    assert matchWith(matchDefault, compileWith(compPosix, "a[/]b"), "a[/]b")  #69 (line in Coconut source)
    assert matchWith(MatchOptions(matchDotsImplicitly=True), "**/*.py", "a/.b/.c.py")  #70 (line in Coconut source)
    assert not matchWith(MatchOptions(ignoreDotSlash=False), "a", "./a")  #71 (line in Coconut source)
    # many wildcards don't take exponential time
    assert not match("*a" * 30 + "b", "a" * 200)  #73 (line in Coconut source)
    assert match("**/" + "*/" * 10 + "x", "/".join(["a",] * 100) + "/x")  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_match)  #64 (line in Coconut source)


def test_decompile() -> None:  #77 (line in Coconut source)
    cases = {  #78 (line in Coconut source)
        "[*]": "[*]",  #79 (line in Coconut source)
        "[.]": "[.]",  #80 (line in Coconut source)
        "**[/]": "[.]",  #81 (line in Coconut source)
        "x[.]": "x.",  #82 (line in Coconut source)
        "[^~-]": "[^~-]",  #83 (line in Coconut source)
        "[^!-]": "[^!-]",  #84 (line in Coconut source)
        "/[a.]": "/a",  #85 (line in Coconut source)
        "/[.!^]": "/[/^!]",  #86 (line in Coconut source)
        "[/!^]": "[/^!]",  #87 (line in Coconut source)
        "<->[0-9]<->": "[0-9][0-9]<->",  #88 (line in Coconut source)
        "a**/**/b": "a**/b",  #89 (line in Coconut source)
        "[cab]": "[a-c]",  #90 (line in Coconut source)
        "<007->": "<7->", "[[:digit:]a-f]": "[0-9a-f]"}  #91 (line in Coconut source)
    assert {pattern: posix(decompile(compile(pattern))) for pattern in cases} == cases  #93 (line in Coconut source)
    assert show(compile("a*")) == 'compile "a*"' and read('compile "a*"') == compile(  #94 (line in Coconut source)
        "a*")  #95 (line in Coconut source)
    assert [compile(decompile(compile(p))) for p in cases] == [  #97 (line in Coconut source)
        compile(p) for p in cases]  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_decompile)  #77 (line in Coconut source)


def test_compile_options() -> None:  #102 (line in Coconut source)
    strict = CompOptions(errorRecovery=False)  #103 (line in Coconut source)
    assert tryCompileWith(strict, "[ab") == Left("compile :: unclosed [] in pattern")  #104 (line in Coconut source)
    assert tryCompileWith(strict, "[[:foo:]]") == Left(  #105 (line in Coconut source)
        "compile :: unknown character class 'foo'")  #106 (line in Coconut source)
    assert tryCompileWith(strict, "<1-") == Left("compile :: unclosed <> in pattern")  #108 (line in Coconut source)
    assert (isinstance)(tryCompileWith(strict, "<a-b>"), Left)  #109 (line in Coconut source)
    assert tryCompileWith(strict._replace(pathSepInRanges=False), "[/]") == Left(  #110 (line in Coconut source)
        "compile :: path separator within []")  #111 (line in Coconut source)
    in_posix = _coconut_partial(match, compileWith(compPosix, "a<1-2>"))  #113 (line in Coconut source)
    assert in_posix("a<1-2>") and not in_posix("a1")  #114 (line in Coconut source)
    literally = CompOptions(wildcards=False, characterRanges=False)  #115 (line in Coconut source)
    assert isLiteral(compileWith(literally, "a*[b]?")) and not isLiteral(compile("a?"))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_compile_options)  #102 (line in Coconut source)


def test_primitive() -> None:  #119 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(literal("a."), numberRange(Just(1), nothing)) == compile("a.<1->")  #120 (line in Coconut source)
    assert literal("a*") == compile("a[*]")  #121 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(recursiveWildcard, wildcard), literal(".")), singleWildcard) == compile(  #122 (line in Coconut source)
        "**/*.?")  #123 (line in Coconut source)
    assert charRange(False, ["a", ("0", "9")]) == compile("[^a0-9]")  #125 (line in Coconut source)
    # (a [.] can only turn out to be at the beginning of a name once it's put after one)
    assert (_coconut_op_U3c_U3e)(literal("a/"), charRange(True, [".", "/"])) == compile("a/[./]")  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_primitive)  #119 (line in Coconut source)


def test_simplify() -> None:  #130 (line in Coconut source)
    cases = {  #131 (line in Coconut source)
        "./a": "a",  #132 (line in Coconut source)
        ".//./a//b": "a/b",  #133 (line in Coconut source)
        "a/././b/*": "a/b/*",  #134 (line in Coconut source)
        "*": "*",  #135 (line in Coconut source)
        ".a/b": ".a/b",  #136 (line in Coconut source)
        "a/.": "a/."}  #137 (line in Coconut source)
    assert (  #139 (line in Coconut source)
        {pattern: posix(decompile(simplify(compile(pattern)))) for pattern in cases}  #140 (line in Coconut source)
        == cases)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_simplify)  #130 (line in Coconut source)


def test_common_directory() -> None:  #145 (line in Coconut source)
    cases = {  #146 (line in Coconut source)
        "[.]/*": ("", "[.]"),  #147 (line in Coconut source)
        "foo/[.]bar/*": ("", "[.]"),  #148 (line in Coconut source)
        "[.]foo/bar/*": ("", "[.]foo/bar/*"),  #149 (line in Coconut source)
        "foo.bar/baz/*": ("foo.bar/baz/", "*"),  #150 (line in Coconut source)
        "[f]oo[.]/bar/*": ("foo./bar/", "*"),  #151 (line in Coconut source)
        ".[.]/foo/*": ("../foo/", "*"),  #152 (line in Coconut source)
        "/usr/lib*": ("/usr/", "lib*"), "a/b": ("a/", "b")}  #153 (line in Coconut source)
    assert {p: commonDirectory(p) for p in cases} == {  #155 (line in Coconut source)
        p: (native(d), compile(r)) for p, (d, r) in cases.items()}  #156 (line in Coconut source)
    assert (  #158 (line in Coconut source)
        [(_coconut_op_U3c_U3e)(literal(d), r) == compile(p) for p in cases for d, r in [commonDirectory(p),]] == [True,  #159 (line in Coconut source)
        ] * len(cases))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_common_directory)  #145 (line in Coconut source)


def _tree(tmp_path: Path) -> None:  #164 (line in Coconut source)
    names = [  #165 (line in Coconut source)
        "System/FilePath/Glob.hs",  #166 (line in Coconut source)
        "System/FilePath/Glob/Base.hs",  #167 (line in Coconut source)
        "System/FilePath/Glob/Directory.hs",  #168 (line in Coconut source)
        "System/FilePath/Glob/Match.hs",  #169 (line in Coconut source)
        "System/FilePath/Glob/Utils.hs",  #170 (line in Coconut source)
        "System/.hidden/Mine.hs",  #171 (line in Coconut source)
        "System/FilePath/.git/Main.hs", "System/README"]  #172 (line in Coconut source)
    consume(  #174 (line in Coconut source)
        map(lambda name: (tmp_path / name).parent.mkdir(parents=True, exist_ok=True), names))  #175 (line in Coconut source)
    consume(map(lambda name: (tmp_path / name).write_text(""), names))  #177 (line in Coconut source)
    os.symlink(tmp_path / "System", tmp_path / "System" / "Loop")  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tree)  #164 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def _found(search: IO[T.Any]) -> T.Any:  #181 (line in Coconut source)
    """What a search finds, with paths written with /s."""  #182 (line in Coconut source)
    return _coconut_tail_call_of(_with_posix)(unIO(search))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_found)  #181 (line in Coconut source)


if TYPE_CHECKING:  #186 (line in Coconut source)
    @_coconut_tco  #186 (line in Coconut source)
    def _with_posix(found: T.Any) -> T.Any:  #186 (line in Coconut source)

        if _coconut.isinstance(found, str):  #188 (line in Coconut source)
            path = found  #188 (line in Coconut source)
            return posix(path)  #188 (line in Coconut source)
        _coconut_case_item_0 = found  #189 (line in Coconut source)
        if _coconut.bool():  #189 (line in Coconut source)
            _coconut_case_found_0 = _coconut_sentinel  #189 (line in Coconut source)
            return (fmap)(_with_posix, _coconut_case_found_0)  #189 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((found,)))  #190 (line in Coconut source)
        if _coconut.isinstance(found, _coconut.abc.Sequence) and not _coconut.isinstance(found, (_coconut.str, _coconut.bytes)) and _coconut.len(found) == 2:  #190 (line in Coconut source)
            matched = found[0]  # pyright: ignore[reportGeneralTypeIssues]  #190 (line in Coconut source)
            unmatched = found[1]  # pyright: ignore[reportGeneralTypeIssues]  #190 (line in Coconut source)
            return (_with_posix(matched), _with_posix(unmatched))  #190 (line in Coconut source)
        _coconut_case_found_1 = _coconut_sentinel  #191 (line in Coconut source)
        return _coconut_case_found_1  #191 (line in Coconut source)


else:  #186 (line in Coconut source)
    @_coconut_tco  #186 (line in Coconut source)
    @_coconut_match_params('0 found', {"found": 'T.Any', "return": 'T.Any'})  #186 (line in Coconut source)
    def _with_posix(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #186 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #186 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #186 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #186 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #186 (line in Coconut source)
        if not _coconut_match_check_0:  #188 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #188 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("path" in _coconut_match_kwargs)):  #188 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("path")  #188 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_0, str)) and ((str is _coconut.str or _coconut_match_fields(_coconut_match_temp_0, str, 'str', 0) is not None)):  #188 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_0  #188 (line in Coconut source)
                    if not _coconut_match_kwargs:  #188 (line in Coconut source)
                        _coconut_match_check_0 = True  #188 (line in Coconut source)
            if _coconut_match_check_0:  #188 (line in Coconut source)
                path = _coconut_match_set_name_path  #188 (line in Coconut source)

                return _coconut_tail_call_of(posix)(path)  #188 (line in Coconut source)

        if not _coconut_match_check_0:  #189 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #189 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("found" in _coconut_match_kwargs)):  #189 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("found")  #189 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, (list, Just)):  #189 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_match_temp_1  #189 (line in Coconut source)
                    if not _coconut_match_kwargs:  #189 (line in Coconut source)
                        _coconut_match_check_0 = True  #189 (line in Coconut source)
            if _coconut_match_check_0:  #189 (line in Coconut source)
                found = _coconut_match_set_name_found  #189 (line in Coconut source)

                return (fmap)(_with_posix, found)  #189 (line in Coconut source)

        if not _coconut_match_check_0:  #190 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #190 (line in Coconut source)
            if _coconut_match_args_len == 1:  #190 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #190 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2):  #190 (line in Coconut source)
                    _coconut_match_set_name_matched = _coconut_match_temp_2[0]  #190 (line in Coconut source)
                    _coconut_match_set_name_unmatched = _coconut_match_temp_2[1]  #190 (line in Coconut source)
                    if not _coconut_match_kwargs:  #190 (line in Coconut source)
                        _coconut_match_check_0 = True  #190 (line in Coconut source)
            if _coconut_match_check_0:  #190 (line in Coconut source)
                matched = _coconut_match_set_name_matched  #190 (line in Coconut source)
                unmatched = _coconut_match_set_name_unmatched  #190 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #190 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((matched, unmatched))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #190 (line in Coconut source)

                return (_with_posix(matched), _with_posix(unmatched))  #190 (line in Coconut source)

        if not _coconut_match_check_0:  #191 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #191 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("found" in _coconut_match_kwargs)):  #191 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("found")  #191 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_3  #191 (line in Coconut source)
                if not _coconut_match_kwargs:  #191 (line in Coconut source)
                    _coconut_match_check_0 = True  #191 (line in Coconut source)
            if _coconut_match_check_0:  #191 (line in Coconut source)
                found = _coconut_match_set_name_found  #191 (line in Coconut source)

                return found  #191 (line in Coconut source)



        if _coconut_match_check_0 is False:  #186 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_posix', _coconut_match_args, _coconut_match_kwargs)  #186 (line in Coconut source)




def test_glob(tmp_path: Path, monkeypatch: T.Any) -> None:  #194 (line in Coconut source)
    _tree(tmp_path)  #195 (line in Coconut source)
    monkeypatch.chdir(tmp_path)  #196 (line in Coconut source)
    patterns = ["**/D*.hs", "**/[MU]*.hs"]  #197 (line in Coconut source)
    found = [  #198 (line in Coconut source)
        ["System/FilePath/Glob/Directory.hs",],  #199 (line in Coconut source)
        ["System/FilePath/Glob/Match.hs", "System/FilePath/Glob/Utils.hs"]]  #200 (line in Coconut source)
    assert _found(globDirWith(GlobOptions(), patterns, "System")) == (found, Nothing())  #202 (line in Coconut source)
    assert _found(globDir(patterns, "System")) == found  #203 (line in Coconut source)
    matched, unmatched = _found(  #204 (line in Coconut source)
        globDirWith(GlobOptions(includeUnmatched=True), patterns, "System"))  #205 (line in Coconut source)
    assert matched == found, TYPE_CHECKING or _coconut_assert_msg('matched == found', 'matched', matched, 'found', found)  #207 (line in Coconut source)
    everything = {  #208 (line in Coconut source)
        "System/README",  #209 (line in Coconut source)
        "System/Loop",  #210 (line in Coconut source)
        "System/.hidden",  #211 (line in Coconut source)
        "System/.hidden/Mine.hs",  #212 (line in Coconut source)
        "System/FilePath",  #213 (line in Coconut source)
        "System/FilePath/Glob.hs",  #214 (line in Coconut source)
        "System/FilePath/Glob",  #215 (line in Coconut source)
        "System/FilePath/Glob/Base.hs",  #216 (line in Coconut source)
        "System/FilePath/.git",  #217 (line in Coconut source)
        "System/FilePath/.git/Main.hs",}  #218 (line in Coconut source)
    assert (  #220 (line in Coconut source)
        (isinstance)(unmatched, Just)  #221 (line in Coconut source)
        and set(unmatched.x) == everything  #222 (line in Coconut source)
        and len(unmatched.x) == len(everything))  #223 (line in Coconut source)
    # the separators are as they are in the pattern
    cases: T.Dict[(_coconut.typing.Tuple[str, str]), T.List[str]] = {  #226 (line in Coconut source)
        ("System", "*//Glob///[U]*.hs"): ["System/FilePath//Glob///Utils.hs",],  #227 (line in Coconut source)
        ("System", "**//[GU]*.hs"): [  #228 (line in Coconut source)
            "System/FilePath//Glob.hs", "System/FilePath/Glob//Utils.hs"],  #229 (line in Coconut source)
        ("System", "File**/"): ["System/FilePath/",],  #231 (line in Coconut source)
        ("System", "File**///"): ["System/FilePath///",],  #232 (line in Coconut source)
        ("System", "File*/"): ["System/FilePath/",],  #233 (line in Coconut source)
        ("System/FilePath", "**//Glob.hs"): ["System/FilePath//Glob.hs",],  #234 (line in Coconut source)
        ("System", "**Path/Glob//Utils.hs"): ["System/FilePath/Glob//Utils.hs",],  #235 (line in Coconut source)
        ("System", "FilePath/*/M*.hs"): ["System/FilePath/Glob/Match.hs",],  #236 (line in Coconut source)
        # (directories above the one that's searched don't count)
        ("System", "**/System/README"): [],  #238 (line in Coconut source)
        ("System", "nothing/*"): [],  #239 (line in Coconut source)
        ("", "System/R*"): ["System/README",],  #240 (line in Coconut source)
        ("", "Sys*/R*"): [(tmp_path / "System" / "README").as_posix(),],  #241 (line in Coconut source)
        ("System", f"{tmp_path}/System/R*"): [  #242 (line in Coconut source)
            (tmp_path / "System" / "README").as_posix(),],  #243 (line in Coconut source)
        ("System", ".*"): ["System/.", "System/..", "System/.hidden"]}  #245 (line in Coconut source)
    assert {(d, p): _found(globDir1(p, d)) for d, p in cases} == cases  #247 (line in Coconut source)
    assert {(d, p): _found(globDir([p, p], d))[0] for d, p in cases if d} == {  #248 (line in Coconut source)
        k: v for k, v in cases.items() if k[0]}  #249 (line in Coconut source)
    assert _found(glob("System/*E")) == ["System/README",]  #251 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_glob)  #194 (line in Coconut source)
