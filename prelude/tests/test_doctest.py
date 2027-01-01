#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x40365c08

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/tests/test_doctest.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Test.DocTest (the doctest package)."""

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
import subprocess  #4 (line in Coconut source)
import sys  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

import pytest  #8 (line in Coconut source)

from prelude.base.io import unIO  #10 (line in Coconut source)
from prelude.base.show import show as show_  #11 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Test.DocTest import Config  #13 (line in Coconut source)
from prelude.Test.DocTest import defaultConfig  #13 (line in Coconut source)
from prelude.Test.DocTest import doctest  #13 (line in Coconut source)
from prelude.Test.DocTest import doctestWithResult  #13 (line in Coconut source)
from prelude.Test.DocTest import expandDirs  #13 (line in Coconut source)
from prelude.Test.DocTest import formatSummary  #13 (line in Coconut source)
from prelude.Test.DocTest import isSuccess  #13 (line in Coconut source)
from prelude.Test.DocTest import Summary  #13 (line in Coconut source)
from prelude.Test.DocTest.Example import Equal  #23 (line in Coconut source)
from prelude.Test.DocTest.Example import mkResult  #23 (line in Coconut source)
from prelude.Test.DocTest.Example import NotEqual  #23 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Test.DocTest.Parse")  # NOQA (all of it is tested)  #24 (line in Coconut source)
from prelude.Test.DocTest.Parse import *  # NOQA (all of it is tested)  #24 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #24 (line in Coconut source)
from prelude.tests.helpers import raised  #25 (line in Coconut source)


def _expected(lines: _coconut.typing.Iterable[T.Any]) -> T.Any:  #28 (line in Coconut source)
    """Lines that are strs, lists of chunks, or a wildcard."""  #29 (line in Coconut source)
    return [  #30 (line in Coconut source)
        line if (isinstance)(line, WildCardLine)  #31 (line in Coconut source)
        else Chunks([PlainChunk(line),] if (isinstance)(line, str) else line)  #32 (line in Coconut source)
        for line in lines]  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expected)  #28 (line in Coconut source)


def _parsed(text: str) -> T.List[T.Any]:  #37 (line in Coconut source)
    return [test.unLoc for test in parseInteractions(Located(Location("Foo.coco", 1), text))]  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parsed)  #37 (line in Coconut source)


def test_interactions() -> None:  #41 (line in Coconut source)
    cases = [  #42 (line in Coconut source)
        (">>> foo\n23", [("foo", ["23",]),]),  #43 (line in Coconut source)
        ("    >>> foo   \n    23", [("foo", ["23",]),]),  #44 (line in Coconut source)
        (">>> foo", [("foo", []),]), (  #45 (line in Coconut source)
            "test\nfoobar\n\n>>> foo\n23\n\n>>> baz\n\n>>> bar\n23\n\nbaz",  #47 (line in Coconut source)
            [("foo", ["23",]), ("baz", []), ("bar", ["23",])]),  #48 (line in Coconut source)
        (">>> a\n>>> b\n1", [("a", []), ("b", ["1",])]), (  #50 (line in Coconut source)
            ">>> :{ first\n next\nsome\n:}\noutput",  #52 (line in Coconut source)
            [(":{ first\n next\nsome\n:}", ["output",]),]),  #53 (line in Coconut source)
        (">>> :{ first\n  :}\n  output", [(":{ first\n:}", ["output",]),]),  #55 (line in Coconut source)
        (" >>> :{ first\n >>> :}\n output", [(":{ first\n:}", ["output",]),]),  #56 (line in Coconut source)
        (" >>> action\n foo\n ...\n bar", [("action", ["foo", WildCardLine(), "bar"]),]), (  #57 (line in Coconut source)
            " >>> action\n foo ... bar",  #59 (line in Coconut source)
            [("action", [[PlainChunk("foo "), WildCardChunk(), PlainChunk(" bar")],]),])]  #60 (line in Coconut source)
    assert [_parsed(text) for text, _ in cases] == [  #63 (line in Coconut source)
        [Example(expression, _expected(lines)) for expression, lines in tests]  #64 (line in Coconut source)
        for _, tests in cases]  #65 (line in Coconut source)
    found = parseInteractions(  #67 (line in Coconut source)
        Located(Location("Foo.coco", 23), "1\n2\n\n>>> 4\n5\n\n>>> 7\n\n>>> 9\n10\n\n11"))  #68 (line in Coconut source)
    assert [(str(test.location), test.unLoc.expression) for test in found] == [  #70 (line in Coconut source)
        ("Foo.coco:26", "4"), ("Foo.coco:29", "7"), ("Foo.coco:31", "9")]  #71 (line in Coconut source)
    assert parseProperties(found[0].__fmap__(const("  prop> foo \nprop>bar"))) == [  #73 (line in Coconut source)
        Located(Location("Foo.coco", 26), Property("foo")),  #74 (line in Coconut source)
        Located(Location("Foo.coco", 27), Property("bar"))]  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_interactions)  #41 (line in Coconut source)


def test_chunks() -> None:  #79 (line in Coconut source)
    dots = WildCardChunk()  #80 (line in Coconut source)
    assert mkLineChunks("foo ... bar ... baz") == [  #81 (line in Coconut source)
        PlainChunk("foo "), dots, PlainChunk(" bar "), dots, PlainChunk(" baz")]  #82 (line in Coconut source)
    assert mkLineChunks("foo .. bar .. baz") == [PlainChunk("foo .. bar .. baz"),]  #84 (line in Coconut source)
    assert mkLineChunks(".. foo bar ..") == [PlainChunk(".. foo bar .."),]  #85 (line in Coconut source)
    assert mkLineChunks("... foo bar ...") == [dots, PlainChunk(" foo bar "), dots]  #86 (line in Coconut source)
    assert mkLineChunks("a....b") == [PlainChunk("a."), dots, PlainChunk("b")]  #87 (line in Coconut source)
    assert mkLineChunks("......") == [dots, dots] and mkLineChunks("") == []  #88 (line in Coconut source)
    assert mkExpectedLine("<BLANKLINE>") == Chunks([PlainChunk(""),])  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_chunks)  #79 (line in Coconut source)


def test_matching() -> None:  #92 (line in Coconut source)
    dots, line = WildCardChunk(), WildCardLine()  #93 (line in Coconut source)
    same = [  #94 (line in Coconut source)
        ([], []), (["a", "b"], ["a", "b"]), (["foo\t",], ["foo  ",]),  #95 (line in Coconut source)
        (["foo", line, "bar"], ["foo", "bar"]), ([line, "foo", "bar"], ["foo", "bar"]),  #96 (line in Coconut source)
        (["foo", "bar", line], ["foo", "bar"]),  #97 (line in Coconut source)
        (["foo", line, "bar"], ["foo", "baz", "bazoom", "bar"]),  #98 (line in Coconut source)
        ([[PlainChunk("foo"), dots, PlainChunk("bar")],], ["foo baz bar",]),  #99 (line in Coconut source)
        ([[PlainChunk("foo"), dots],], ["foo baz bar",])]  #100 (line in Coconut source)
    assert (  #102 (line in Coconut source)
        [mkResult(_expected(expected), actual) for expected, actual in same]  #103 (line in Coconut source)
        == [Equal(),] * len(same))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_matching)  #92 (line in Coconut source)


@pytest.mark.parametrize(  #108 (line in Coconut source)
    "expected, actual, message", [  #109 (line in Coconut source)
        ([[WildCardChunk(), PlainChunk("baz")],], ["foo baz bar",], """
expected: ...baz
 but got: foo baz bar
                 ^"""),  #114 (line in Coconut source)
        ([[PlainChunk("fuu"), WildCardChunk()],], ["foo baz bar",], """
expected: fuu...
 but got: foo baz bar
           ^"""),  #118 (line in Coconut source)
        (["foo",], ["bar",], """
expected: foo
 but got: bar
          ^"""),  #122 (line in Coconut source)
        (["foo", "bar"], ["foo", "baz"], """
expected: foo
          bar
 but got: foo
          baz
            ^"""),  #128 (line in Coconut source)
        (["foo\xa0bar",], ["foo bar",], r"""
expected: foo\160bar
 but got: foo bar
             ^"""),  #132 (line in Coconut source)
        (["foo",], ["fo",], """
expected: foo
 but got: fo
            ^"""),  #136 (line in Coconut source)
        (["foo", "bar", "bat"], ["foo", "baz", "bax"], """
expected: foo
          bar
          bat
 but got: foo
          baz
            ^
          bax"""),  #144 (line in Coconut source)
        (["foo", WildCardLine(), "bar", "bat"], ["foo", "xxx", "yyy", "baz", "bxx"], """
expected: foo
          ...
          bar
          bat
 but got: foo
          xxx
          yyy
          baz
            ^
          bxx"""),  #155 (line in Coconut source)
        ([[PlainChunk("foo "), WildCardChunk(), PlainChunk(" bar bat")],], ["foo xxx yyy baz bxx",], """
expected: foo ... bar bat
 but got: foo xxx yyy baz bxx
                        ^"""), (  #159 (line in Coconut source)
            [[PlainChunk("foo "), WildCardChunk(), PlainChunk(" bar bat")],],  #161 (line in Coconut source)
            ["foo 123456789 123456789 xxx yyy baz bxx",],  #162 (line in Coconut source)
            """
expected: foo ... bar bat
 but got: foo 123456789 123456789 xxx yyy baz bxx
          foo ........................... ba^""")],  #166 (line in Coconut source)
    ids=range(10))  #169 (line in Coconut source)
@_coconut_lazy_annotated  #171 (line in Coconut source)
def test_mismatches(expected: T.Any, actual: T.List[str], message: str) -> None:  #171 (line in Coconut source)
    assert mkResult(_expected(expected), actual) == NotEqual(message.split("\n")[1:])  #172 (line in Coconut source)



def test_extraction() -> None:  #175 (line in Coconut source)
    source = r'''"""The module.

>>> 1 + 1
2
"""
operator <+>
text = """not documentation: >>> 3"""
other = "# >>> 4"  # >>> 5
#: >>> a
#: 6
a = 6
def f(x) =
    r"""
    >>> "\n"
    '\n'
    """
    x
def g(x) =
    """>>> "\\n"  # \"""
    '\\n'
    """
    x
# $setup
# >>> b = 7
# an ordinary comment
'''  #201 (line in Coconut source)
    module = parseModule(extractFrom("M", "M.coco", source))  #202 (line in Coconut source)
    of = lambda tests: [(test.location.line, test.unLoc.expression) for test in tests]  #203 (line in Coconut source)
    assert module.moduleName == "M" and [of(tests) for tests in module.moduleContent] == [  #204 (line in Coconut source)
        [(3, "1 + 1"),], [(9, "a"),], [(14, '"\\n"'),], [(19, '"\\n"  # """'),]]  #205 (line in Coconut source)
    assert module.moduleSetup.__fmap__(of) == Just([(24, "b = 7"),])  #207 (line in Coconut source)
    assert parseModule(extractFrom("M", "M.coco", '"""$setup"""')) == Module(  #208 (line in Coconut source)
        "M", nothing, [])  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_extraction)  #175 (line in Coconut source)


_FIB = '''"""A module to check."""

import typing as T
from prelude.base.io import IO, putStrLn
from prelude.base.types import Unit
from prelude.Test.QuickCheck import NonNegative

operator <+>

# $setup
# >>> twenty = 20

def fib(n: int) -> int =
    """
    The Fibonacci numbers.

    >>> fib(10)
    55
    >>> map(fib, range(5)) |> list
    [0, 1, 1, 2, 3]
    >>> n = 6
    >>> fib(n), fib(twenty)
    (8, 6765)
    >>> it[0]
    8

    prop> def (n: NonNegative[int]) => fib(n.getNonNegative % 20) >= 0
    """
    n if n < 2 else fib(n - 1) + fib(n - 2)

def (x: int) <+> (y: int) -> int =
    """
    >>> 1 <+> 2
    3

    prop> x <+> y == y <+> x
    prop> def (xs: int[]) => list(reversed(list(reversed(xs)))) == xs
    """
    x + y

def hello(name: str) -> IO[Unit] =
    """
    >>> hello("you")
    Hello, you!
    >>> hello("a\\\\n\\\\nb")
    Hello, a
    <BLANKLINE>
    b!
    >>> hello(3)
    *** Exception: TypeError: ...
    >>> print("first\\\\nmiddle\\\\nlast")
    first
    ...
    last
    >>> :{
        def twice(x) =
            x * 2
        twice(4)
    :}
    8
    """
    putStrLn("Hello, " + name + "!")
'''  #275 (line in Coconut source)


def _check(  #278 (line in Coconut source)
    path: T.Any,  #279 (line in Coconut source)
    capsys: T.Any,  #280 (line in Coconut source)
    config: Config=defaultConfig) -> (  #281 (line in Coconut source)
    _coconut.typing.Tuple[Summary, str]):  #282 (line in Coconut source)
    """Checks a file, and gives what it says."""  #283 (line in Coconut source)
    summary = unIO(doctestWithResult(config, [str(path),]))  #284 (line in Coconut source)
    return (summary, capsys.readouterr().err.replace(str(path), "FILE"))  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check)  #278 (line in Coconut source)


def test_checking(tmp_path: T.Any, capsys: T.Any) -> None:  #288 (line in Coconut source)
    path = tmp_path / "Fibonacci.coco"  #289 (line in Coconut source)
    path.write_text(_FIB, encoding="utf-8")  #290 (line in Coconut source)
    summary, said = _check(path, capsys)  #291 (line in Coconut source)
    assert said == "Examples: 15  Tried: 15  Errors: 0  Failures: 0\n", TYPE_CHECKING or _coconut_assert_msg('said == "Examples: 15  Tried: 15  Errors: 0  Failures: 0\\n"', 'said', said)  #292 (line in Coconut source)
    assert summary == Summary(15, 15, 0, 0)  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_checking)  #288 (line in Coconut source)


def test_failures(tmp_path: T.Any, capsys: T.Any) -> None:  #296 (line in Coconut source)
    path = tmp_path / "failing_module.py"  #297 (line in Coconut source)
    path.write_text(  #298 (line in Coconut source)
        '''"""
>>> x = Just(1) if (. > 0)(1) else 0
>>> 23
42
>>> skipped

prop> x > 3
prop> x +
"""
from prelude import Just

def f():
    """
    >>> x
    *** Exception: NameError: ...
    >>> :{ x
    """

def g():
    """
    >>> Just("a")
    Just "a"
    """
''',  #322 (line in Coconut source)
        encoding="utf-8")  #323 (line in Coconut source)
    summary, said = _check(path, capsys)  #325 (line in Coconut source)
    assert summary == Summary(8, 7, 2, 3)  #326 (line in Coconut source)
    assert "FILE:3: failure in expression `23'\nexpected: 42\n but got: 23\n          ^\n\n" in said, TYPE_CHECKING or _coconut_assert_msg('"FILE:3: failure in expression `23\'\\nexpected: 42\\n but got: 23\\n          ^\\n\\n" in said', 'said', said)  #327 (line in Coconut source)
    assert "FILE:7: failure in expression `x > 3'\n*** Failed! Falsified (after 1 test" in said, TYPE_CHECKING or _coconut_assert_msg('"FILE:7: failure in expression `x > 3\'\\n*** Failed! Falsified (after 1 test" in said', 'said', said)  #331 (line in Coconut source)
    assert "FILE:8: error in expression `x +'\n*** Exception: CoconutParseError" in said, TYPE_CHECKING or _coconut_assert_msg('"FILE:8: error in expression `x +\'\\n*** Exception: CoconutParseError" in said', 'said', said)  #335 (line in Coconut source)
    assert "FILE:16: error in expression `:{ x'\nunterminated multi-line command\n\n" in said, TYPE_CHECKING or _coconut_assert_msg('"FILE:16: error in expression `:{ x\'\\nunterminated multi-line command\\n\\n" in said', 'said', said)  #336 (line in Coconut source)
    assert "FILE:21: failure in expression `Just(\"a\")'\nexpected: Just \"a\"\n but got: Just(" in said, TYPE_CHECKING or _coconut_assert_msg('"FILE:21: failure in expression `Just(\\"a\\")\'\\nexpected: Just \\"a\\"\\n but got: Just(" in said', 'said', said)  #340 (line in Coconut source)
    # (Haskell's show, and stopping early)
    shown, _ = _check(path, capsys, defaultConfig._replace(interactivePrint=show_))  #345 (line in Coconut source)
    assert shown == Summary(8, 7, 2, 2)  #346 (line in Coconut source)
    stopped, _ = _check(path, capsys, Config(failFast=True))  #347 (line in Coconut source)
    assert stopped == Summary(8, 2, 0, 1)  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_failures)  #296 (line in Coconut source)


def test_groups(tmp_path: T.Any, capsys: T.Any) -> None:  #351 (line in Coconut source)
    path = tmp_path / "module_with_groups.py"  #352 (line in Coconut source)
    path.write_text(  #353 (line in Coconut source)
        '"""\n>>> x = 1\n"""\ndef f():\n    """\n    >>> x\n    1\n    """\n',  #354 (line in Coconut source)
        encoding="utf-8")  #355 (line in Coconut source)
    assert _check(path, capsys)[0] == Summary(2, 2, 0, 1)  #357 (line in Coconut source)
    assert _check(path, capsys, Config(fastMode=True))[0] == Summary(2, 2, 0, 0)  #358 (line in Coconut source)
    broken = tmp_path / "module_with_setup.py"  #359 (line in Coconut source)
    broken.write_text("# $setup\n# >>> 1 + x\n\n#: >>> skipped\n", encoding="utf-8")  #360 (line in Coconut source)
    summary, said = _check(broken, capsys)  #361 (line in Coconut source)
    assert (  #362 (line in Coconut source)
        summary == Summary(2, 1, 0, 1)  #363 (line in Coconut source)
        and "expected: \n but got: *** Exception: NameError" in said)  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_groups)  #351 (line in Coconut source)


def test_verbose(tmp_path: T.Any, capsys: T.Any) -> None:  #368 (line in Coconut source)
    path = tmp_path / "verbose_module.py"  #369 (line in Coconut source)
    path.write_text('"""\n>>> 1 + 1\n2\n\nprop> True\n"""\n', encoding="utf-8")  #370 (line in Coconut source)
    unIO(doctest(["--verbose", str(path)]))  #371 (line in Coconut source)
    assert capsys.readouterr().err.replace(str(path), "FILE") == """### Started execution at FILE:2.
### example:
1 + 1
### Successful!

### Started execution at FILE:5.
### property:
True
### Successful!

# Final summary:
Examples: 2  Tried: 2  Errors: 0  Failures: 0
"""  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_verbose)  #368 (line in Coconut source)


def test_command(tmp_path: T.Any, capsys: T.Any) -> None:  #387 (line in Coconut source)
    (tmp_path / "inside").mkdir()  #388 (line in Coconut source)
    consume(  #389 (line in Coconut source)
        ((tmp_path / name).write_text(text, encoding="utf-8")  #390 (line in Coconut source)
        for name, text in (  #391 (line in Coconut source)
            ("one.coco", '">>>"\n"""\n>>> (. + 1)(1)\n2\n"""'), ("one.py", "x = 1\n"),  #392 (line in Coconut source)
            ("inside/two.py", "#: >>> 1\n#: 2\n"), ("notes.txt", ">>> 1"))))  #393 (line in Coconut source)
    found = [os.path.relpath(file, tmp_path) for file in expandDirs(str(tmp_path))]  #396 (line in Coconut source)
    assert found == [os.path.join("inside", "two.py"), "one.coco"]  #397 (line in Coconut source)
    assert expandDirs("foo bar") == ["foo bar",]  #398 (line in Coconut source)
    ran = subprocess.run(  #399 (line in Coconut source)
        [sys.executable, "-m", "prelude.Test.DocTest", str(tmp_path)],  #400 (line in Coconut source)
        capture_output=True, text=True, encoding="utf-8", cwd=tmp_path,  #401 (line in Coconut source)
        env={**os.environ, "PYTHONPATH": os.pathsep.join(sys.path)})  #402 (line in Coconut source)
    assert ran.returncode == 1 and ran.stderr.endswith(  #404 (line in Coconut source)
        "Examples: 2  Tried: 2  Errors: 0  Failures: 1\n")  #405 (line in Coconut source)
    exits = [raised(lambda: unIO(doctest(args))) for args in ([], ["--wrong", "x"])]  #407 (line in Coconut source)
    assert [type(exc) for exc in exits] == [SystemExit,] * 2  #408 (line in Coconut source)
    assert "unrecognized option `--wrong'" in capsys.readouterr().err  #409 (line in Coconut source)
    unIO(doctest(["--help",]))  #410 (line in Coconut source)
    assert capsys.readouterr().out.startswith("Usage:")  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_command)  #387 (line in Coconut source)


def test_summary() -> None:  #414 (line in Coconut source)
    both = Summary(1, 2, 3, 4).__mappend__(Summary(1, 1, 1, 1))  #415 (line in Coconut source)
    assert (  #416 (line in Coconut source)
        formatSummary(both)  #417 (line in Coconut source)
        == "Examples: 2  Tried: 3  Errors: 4  Failures: 5"  #418 (line in Coconut source)
        == show_(both))  #419 (line in Coconut source)
    assert not isSuccess(both) and isSuccess(Summary.__mempty__())  #421 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_summary)  #414 (line in Coconut source)
