#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x83d553a7

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/tests/test_regex.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Text.Regex, and its Base, TDFA, Posix, and PCRE modules."""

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



import random  #3 (line in Coconut source)
import re  #4 (line in Coconut source)

if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

import prelude.Text.Regex.PCRE as PCRE  #8 (line in Coconut source)
import prelude.Text.Regex.Posix as Posix  #9 (line in Coconut source)
import prelude.Text.Regex.TDFA as TDFA  #10 (line in Coconut source)
from prelude.base.classes import asTypeOf  #11 (line in Coconut source)
from prelude.base.show import show  #12 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Left  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.Data.Array import elems  #14 (line in Coconut source)
from prelude.Text.Regex import matchRegex  #15 (line in Coconut source)
from prelude.Text.Regex import matchRegexAll  #15 (line in Coconut source)
from prelude.Text.Regex import mkRegex  #15 (line in Coconut source)
from prelude.Text.Regex import mkRegexWithOpts  #15 (line in Coconut source)
from prelude.Text.Regex import splitRegex  #15 (line in Coconut source)
from prelude.Text.Regex import subRegex  #15 (line in Coconut source)
from prelude.Text.Regex.TDFA import _coconut_op_U3d_U7e  #23 (line in Coconut source)
from prelude.Text.Regex.TDFA import _coconut_op_U3d_U7e_U7e  #23 (line in Coconut source)
from prelude.Text.Regex.TDFA import CompOption  #24 (line in Coconut source)
from prelude.Text.Regex.TDFA import ExecOption  #24 (line in Coconut source)
from prelude.Text.Regex.TDFA import MatchResult  #24 (line in Coconut source)
from prelude.Text.Regex.TDFA import compile_  #24 (line in Coconut source)
from prelude.Text.Regex.TDFA import defaultExecOpt  #24 (line in Coconut source)
from prelude.Text.Regex.TDFA import getAllMatches  #24 (line in Coconut source)
from prelude.Text.Regex.TDFA import getAllSubmatches  #24 (line in Coconut source)
from prelude.Text.Regex.TDFA import getAllTextMatches  #24 (line in Coconut source)
from prelude.Text.Regex.TDFA import getAllTextSubmatches  #24 (line in Coconut source)
from prelude.Text.Regex.TDFA import makeRegex  #24 (line in Coconut source)
from prelude.Text.Regex.TDFA import makeRegexM  #24 (line in Coconut source)
from prelude.Text.Regex.TDFA import makeRegexOpts  #24 (line in Coconut source)
from prelude.Text.Regex.TDFA import matchAll  #24 (line in Coconut source)
from prelude.Text.Regex.TDFA import matchM  #24 (line in Coconut source)
from prelude.Text.Regex.TDFA import matchOnce  #24 (line in Coconut source)
from prelude.Text.Regex.TDFA import matchOnceText  #24 (line in Coconut source)
from prelude.tests.helpers import raised  #42 (line in Coconut source)

if TYPE_CHECKING:  #44 (line in Coconut source)
    Place = _coconut.TypeAliasType("Place", '_coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]')  # type: _coconut.typing.TypeAlias  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    Place = _coconut_type_alias('Place', '_coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]', _coconut.globals())  #44 (line in Coconut source)



def _places(pattern: str, s: str) -> _coconut.typing.Sequence[Place]:  #47 (line in Coconut source)
    """Where the first match and its groups are, as in AT&T's tests."""  #48 (line in Coconut source)
    return [  #49 (line in Coconut source)
        (start, start + size) if start >= 0 else None  #50 (line in Coconut source)
        for start, size in getAllSubmatches((_coconut_op_U3d_U7e)(s, pattern))]  #51 (line in Coconut source)


# From AT&T's testregex suite, which is about what POSIX says matches what:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_places)  #47 (line in Coconut source)


_basic: T.List[(_coconut.typing.Tuple[str, str, _coconut.typing.Sequence[Place]])] = [  #57 (line in Coconut source)
    ("abracadabra$", "abracadabracadabra", [(7, 18),]),  #58 (line in Coconut source)
    ("a...b", "abababbb", [(2, 7),]),  #59 (line in Coconut source)
    ("XXXXXX", "..XXXXXX", [(2, 8),]),  #60 (line in Coconut source)
    ("[]]", "]]a", [(0, 1),]),  #61 (line in Coconut source)
    ("[^]]", "]]a", [(2, 3),]),  #62 (line in Coconut source)
    (".*", "", [(0, 0),]),  #63 (line in Coconut source)
    ("^^", "", [(0, 0),]),  #64 (line in Coconut source)
    ("$$", "", [(0, 0),]),  #65 (line in Coconut source)
    ("a+a+a+", "xaaaay", [(1, 5),]),  #66 (line in Coconut source)
    ("(ab)", "zab", [(1, 3), (1, 3)]),  #67 (line in Coconut source)
    ("(a*)*", "a", [(0, 1), (0, 1)]),  #68 (line in Coconut source)
    ("(a*)*", "x", [(0, 0), (0, 0)]),  #69 (line in Coconut source)
    ("(a*)*", "aaaaaax", [(0, 6), (0, 6)]),  #70 (line in Coconut source)
    ("(a*)+", "aaaaaax", [(0, 6), (0, 6)]),  #71 (line in Coconut source)
    ("([ab]*)*", "ababab", [(0, 6), (0, 6)]),  #72 (line in Coconut source)
    ("([^b]*)*", "aaaaaab", [(0, 6), (0, 6)]),  #73 (line in Coconut source)
    ("((z)+|a)*", "zabcde", [(0, 2), (1, 2), None]),  #74 (line in Coconut source)
    ("(a|ab)(c|bcd)(d*)", "abcd", [(0, 4), (0, 2), (2, 3), (3, 4)]),  #75 (line in Coconut source)
    ("(ab|a)(bcd|c)(d*)", "abcd", [(0, 4), (0, 2), (2, 3), (3, 4)]),  #76 (line in Coconut source)
    ("(a*)(b|abc)", "abc", [(0, 3), (0, 0), (0, 3)]),  #77 (line in Coconut source)
    ("((..)|(.)){2}", "aaa", [(0, 3), (2, 3), None, (2, 3)]),  #78 (line in Coconut source)
    ("(a|ab|c|bcd)*(d*)", "ababcd", [(0, 6), (3, 6), (6, 6)]),  #79 (line in Coconut source)
    ("(..)*(...)*", "abcde", [(0, 5), (0, 2), (2, 5)]),  #80 (line in Coconut source)
    ("x{2,3}(y)?", "xxxxy", [(0, 3), None]),  #81 (line in Coconut source)
    ("(Ab|cD)*", "aBcD", [(0, 0), None]),  #82 (line in Coconut source)
    ("[[:upper:]]", "aB", [(1, 2),]),  #83 (line in Coconut source)
    ("[[.a.]-c[=x=]]+", "zabcxd", [(1, 5),]),  #84 (line in Coconut source)
    ("a{2}|b{0}c", "bcaa", [(1, 2),]),  #85 (line in Coconut source)
    ("[a-]+", "b-a", [(1, 3),]),  #86 (line in Coconut source)
    ("a|b|c|d|e|f|g", "xg", [(1, 2),]),  #87 (line in Coconut source)
    ("\\<w\\w*\\>", "aw wow", [(3, 6),]),  #88 (line in Coconut source)
    ("a{,2}", "xa{,2}", [(1, 6),])]  #89 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #57 (line in Coconut source)


def test_posix() -> None:  #93 (line in Coconut source)
    assert (  #94 (line in Coconut source)
        [(p, s, _places(p, s)) for p, s, places in _basic if _places(p, s) != places]  #95 (line in Coconut source)
        == [])  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_posix)  #93 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def _random_pattern(gen: random.Random, depth: int) -> str:  #100 (line in Coconut source)
    again = lambda: _random_pattern(gen, depth - 1)  #101 (line in Coconut source)
    _coconut_case_match_to_0 = gen.randrange(7 if depth else 2)  #102 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #103 (line in Coconut source)
    if TYPE_CHECKING:  #103 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #103 (line in Coconut source)
    _coconut_case_match_check_0 = True  #103 (line in Coconut source)
    if _coconut_case_match_check_0:  #103 (line in Coconut source)
        _coconut_case_match_check_0 = False  #103 (line in Coconut source)
        if not _coconut_case_match_check_0:  #103 (line in Coconut source)
            if _coconut_case_match_to_0 == 0:  #103 (line in Coconut source)
                _coconut_case_match_check_0 = True  #103 (line in Coconut source)

        if not _coconut_case_match_check_0:  #103 (line in Coconut source)
            if _coconut_case_match_to_0 == 1:  #103 (line in Coconut source)
                _coconut_case_match_check_0 = True  #103 (line in Coconut source)

    if _coconut_case_match_check_0 is True:  #103 (line in Coconut source)
        return _coconut_tail_call_of(gen.choice)(["a", "b", "ab", "[ab]"])  #103 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #104 (line in Coconut source)
        if TYPE_CHECKING:  #104 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #104 (line in Coconut source)
        if _coconut_case_match_to_0 == 2:  #104 (line in Coconut source)
            _coconut_case_match_check_0 = True  #104 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #104 (line in Coconut source)
            return f"({again()}|{again()})"  #104 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #105 (line in Coconut source)
        if TYPE_CHECKING:  #105 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #105 (line in Coconut source)
        if _coconut_case_match_to_0 == 3:  #105 (line in Coconut source)
            _coconut_case_match_check_0 = True  #105 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #105 (line in Coconut source)
            return (f'({again()}){gen.choice(["*", "+", "?", "{2}", "{1,2}", "{0,2}", "{2,}"])}')  #106 (line in Coconut source)
    return again() + again()  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_random_pattern)  #100 (line in Coconut source)


def _expected(pattern: str, s: str) -> _coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]:  #111 (line in Coconut source)
    """The longest leftmost match, by trying them all."""  #112 (line in Coconut source)
    regex = re.compile(pattern)  #113 (line in Coconut source)
    return next((  #114 (line in Coconut source)
            (i, j)  #116 (line in Coconut source)
            for i in range(len(s) + 1)  #117 (line in Coconut source)
            for j in range(len(s), i - 1, -1)  #118 (line in Coconut source)
            if regex.fullmatch(s, i, j)),  #119 (line in Coconut source)
        None)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expected)  #111 (line in Coconut source)


def test_random_patterns() -> None:  #125 (line in Coconut source)
    gen = random.Random(1)  #126 (line in Coconut source)
    cases = [  #127 (line in Coconut source)
        (_random_pattern(gen, 3), "".join(gen.choices("ab", k=gen.randrange(7))))  #128 (line in Coconut source)
        for _ in range(500)]  #129 (line in Coconut source)
    assert (  #131 (line in Coconut source)
        [(p, s) for p, s in cases if (_places(p, s)[:1] or [None,])[0] != _expected(p, s)]  #132 (line in Coconut source)
        == [])  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_random_patterns)  #125 (line in Coconut source)


def test_hard_patterns() -> None:  #137 (line in Coconut source)
    assert _places("(a*)*b", "a" * 300) == []  #138 (line in Coconut source)
    assert (  #139 (line in Coconut source)
        _places("(a|aa)+$", "a" * 300 + "b") == []  #140 (line in Coconut source)
        and _places("(a?){30}a{30}", "a" * 30)[0] == (0, 30))  #141 (line in Coconut source)
    assert len(getAllMatches((_coconut_op_U3d_U7e)("word " * 5000, "[a-z]+"))) == 5000  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_hard_patterns)  #137 (line in Coconut source)


def test_errors() -> None:  #146 (line in Coconut source)
    assert isinstance(compile_(CompOption(), defaultExecOpt, "(a"), Left)  #147 (line in Coconut source)
    assert "never" not in str(raised(lambda: makeRegex("*a"))) and "isn't a regular expression" in str(  #148 (line in Coconut source)
        raised(lambda: makeRegex("*a")))  #149 (line in Coconut source)
    assert "Text.Regex.PCRE" in str(raised(lambda: makeRegex("(a)\\1")))  #151 (line in Coconut source)
    assert "[:alhpa:]" in str(raised(lambda: makeRegex("[[:alhpa:]]")))  #152 (line in Coconut source)
    assert all(  #153 (line in Coconut source)
        (raised(lambda: makeRegex(p)) for p in ["a)", "[z-a]", "[]", "a{3,2}", "[a", "a|*"]))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_errors)  #146 (line in Coconut source)


def test_match_result() -> None:  #158 (line in Coconut source)
    result = (_coconut_op_U3d_U7e)("key = 12", "([a-z]+) *(=)")  #159 (line in Coconut source)
    start, m, rest, groups = result  #160 (line in Coconut source)
    assert (start, m, rest, groups) == ("", "key =", " 12", ["key", "="])  #161 (line in Coconut source)
    assert (result.mrMatch, result.mrSubList, elems(result.mrSubs)) == (  #162 (line in Coconut source)
        m, groups, [m, *groups])  #163 (line in Coconut source)
    missing = (_coconut_op_U3d_U7e)("abc", "[0-9]")  #165 (line in Coconut source)
    assert result and not missing and list(missing) == ["abc", "", "", []]  #166 (line in Coconut source)
    assert getAllTextMatches((_coconut_op_U3d_U7e)("1, 2, 34", "[0-9]+")) == ["1", "2", "34"]  #167 (line in Coconut source)
    assert getAllMatches((_coconut_op_U3d_U7e)("1, 2, 34", "[0-9]+")) == [(0, 1), (3, 1), (6, 2)]  #168 (line in Coconut source)
    assert getAllTextSubmatches(result) == [m, *groups] and getAllTextSubmatches(missing) == [] == getAllSubmatches(  #169 (line in Coconut source)
        missing)  #170 (line in Coconut source)
    assert Just(m) == Just(((_coconut_op_U3d_U7e)("key = 12", "[a-z]+ =")).mrMatch) and result == ((_coconut_op_U3d_U7e)(  #172 (line in Coconut source)
        "key = 12", "([a-z]+) *(=)"))  #173 (line in Coconut source)
    assert (  #175 (line in Coconut source)
        ((_coconut_op_U3d_U7e)(b"\xff12", b"[0-9]+")).mrMatch == b"12"  #176 (line in Coconut source)
        and getAllMatches((_coconut_op_U3d_U7e)(b"\xff1", b"[0-9]+")) == [(1, 1),])  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_match_result)  #158 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def _maybe(m: T.Any) -> T.Any:  #181 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(m, nothing)  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe)  #181 (line in Coconut source)


def test_match_types() -> None:  #184 (line in Coconut source)
    regex = makeRegex("([a-z])([0-9])?")  #185 (line in Coconut source)
    s = "a1 b 2"  #186 (line in Coconut source)
    assert ((  #187 (line in Coconut source)
            TDFA.match(regex, s, bool),  #189 (line in Coconut source)
            TDFA.match(regex, s, int),  #190 (line in Coconut source)
            TDFA.match(regex, s, str))  #191 (line in Coconut source)
        == (True, 2, "a1"))  #193 (line in Coconut source)
    assert TDFA.match(regex, s, T.List[T.List[str]]) == [  #195 (line in Coconut source)
        ["a1", "a", "1"], ["b", "b", ""]]  #196 (line in Coconut source)
    assert (  #198 (line in Coconut source)
        TDFA.match(regex, s) == MatchResult(regex, s)  #199 (line in Coconut source)
        and TDFA.match(regex, "123", str) == "")  #200 (line in Coconut source)
    assert (  #202 (line in Coconut source)
        _maybe(matchM(regex, s, str)) == Just("a1")  #203 (line in Coconut source)
        and _maybe(matchM(regex, "1", str)) == nothing)  #204 (line in Coconut source)
    assert _maybe((_coconut_op_U3d_U7e_U7e)("a1", regex)) == Just(MatchResult(regex, "a1")) and _maybe((_coconut_op_U3d_U7e_U7e)("1", regex)) == nothing == _maybe(  #206 (line in Coconut source)
        makeRegexM("("))  #207 (line in Coconut source)
    assert show(matchAll(regex, "a")) == "[array (0,2) [(0,(0,1)),(1,(0,1)),(2,(-1,0))]]"  #209 (line in Coconut source)
    assert matchOnce(regex, "1") == nothing == matchOnceText(regex, "1")  #210 (line in Coconut source)
    _coconut_match_to_0 = matchOnceText(regex, "1b2c")  #211 (line in Coconut source)
    _coconut_match_check_0 = False  #211 (line in Coconut source)
    if TYPE_CHECKING:  #211 (line in Coconut source)
        _coconut_match_set_name_b = _coconut.unmatched  #211 (line in Coconut source)
        _coconut_match_set_name_texts = _coconut.unmatched  #211 (line in Coconut source)
        _coconut_match_set_name_a = _coconut.unmatched  #211 (line in Coconut source)
        b = _coconut.unmatched  #211 (line in Coconut source)
        texts = _coconut.unmatched  #211 (line in Coconut source)
        a = _coconut.unmatched  #211 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #211 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #211 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #211 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[0]  #211 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 3):  #211 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_1[0]  #211 (line in Coconut source)
                _coconut_match_set_name_texts = _coconut_match_temp_1[1]  #211 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_1[2]  #211 (line in Coconut source)
                _coconut_match_check_0 = True  #211 (line in Coconut source)
        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #211 (line in Coconut source)
            _coconut_match_check_0 = None  #211 (line in Coconut source)
            _coconut_match_left_out_0 = (_coconut_match_to_0, Just, 'Just', 1, ())  #211 (line in Coconut source)
    if _coconut_match_check_0:  #211 (line in Coconut source)
        b = _coconut_match_set_name_b  #211 (line in Coconut source)
        texts = _coconut_match_set_name_texts  #211 (line in Coconut source)
        a = _coconut_match_set_name_a  #211 (line in Coconut source)
    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #211 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'Just((b, texts, a)) = matchOnceText(regex, "1b2c")\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #211 (line in Coconut source)
    if not _coconut_match_check_0:  #211 (line in Coconut source)
        raise _coconut_MatchError('Just((b, texts, a)) = matchOnceText(regex, "1b2c")', _coconut_match_to_0, (), not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #211 (line in Coconut source)

    assert (b, elems(texts), a) == (  #212 (line in Coconut source)
        "1", [("b2", (1, 2)), ("b", (1, 1)), ("2", (2, 1))], "c")  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_match_types)  #184 (line in Coconut source)


def test_options() -> None:  #217 (line in Coconut source)
    find = lambda options, p, s: getAllTextMatches(  #218 (line in Coconut source)
        MatchResult(makeRegexOpts(options, defaultExecOpt, p), s))  #219 (line in Coconut source)
    s = "One\none\ntwo"  #221 (line in Coconut source)
    assert find(CompOption(caseSensitive=False), "^one$", s) == ["One", "one"]  #222 (line in Coconut source)
    assert find(CompOption(multiline=False), "^one.*", s) == [] and find(CompOption(multiline=False), "[^x]+", s) == [  #223 (line in Coconut source)
        s,]  #224 (line in Coconut source)
    assert find(CompOption(), "[^x]+", s) == s.split("\n")  #226 (line in Coconut source)
    assert (  #227 (line in Coconut source)
        getAllSubmatches(  #228 (line in Coconut source)
            MatchResult(makeRegexOpts(CompOption(), ExecOption(False), "(a)"), "a"))  #229 (line in Coconut source)
        == [(0, 1),])  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_options)  #217 (line in Coconut source)


def test_basic_regular_expressions() -> None:  #235 (line in Coconut source)
    find = lambda p, s: getAllTextSubmatches(  #236 (line in Coconut source)
        MatchResult(Posix.makeRegexOpts(Posix.compBlank, Posix.execBlank, p), s))  #237 (line in Coconut source)
    assert (  #239 (line in Coconut source)
        find("\\(a*\\)b$", "aab") == ["aab", "aa"]  #240 (line in Coconut source)
        and find("*a+(b|c)", "*a+(b|c)") == ["*a+(b|c)",])  #241 (line in Coconut source)
    assert (  #243 (line in Coconut source)
        find("a\\{2\\}", "aaa") == ["aa",]  #244 (line in Coconut source)
        and find("a^b$c", "a^b$c") == ["a^b$c",]  #245 (line in Coconut source)
        and find("a\\|b", "b") == ["b",])  #246 (line in Coconut source)
    comp = Posix.compExtended | Posix.compIgnoreCase | Posix.compNoSub  #248 (line in Coconut source)
    assert (  #249 (line in Coconut source)
        getAllTextSubmatches(  #250 (line in Coconut source)
            MatchResult(Posix.makeRegexOpts(comp, Posix.execBlank, "(A)"), "a"))  #251 (line in Coconut source)
        == ["a",])  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_basic_regular_expressions)  #235 (line in Coconut source)


def test_pcre() -> None:  #257 (line in Coconut source)
    html = "<b>one</b> <b>two</b>"  #258 (line in Coconut source)
    regex = PCRE.makeRegex("<b>(.*?)</b>")  #259 (line in Coconut source)
    assert MatchResult(regex, html).mrSubList == ["one",] and PCRE.match(regex, html, list) == [  #260 (line in Coconut source)
        ["<b>one</b>", "one"], ["<b>two</b>", "two"]]  #261 (line in Coconut source)
    assert PCRE.match(PCRE.makeRegex(r"(a)|(b)\2"), "bb", list) == [["bb", "", "b"],]  #263 (line in Coconut source)
    assert (  #264 (line in Coconut source)
        PCRE.match(  #265 (line in Coconut source)
            PCRE.makeRegexOpts(PCRE.compCaseless, PCRE.execBlank, b"a|ab"), b"AB", bytes)  #266 (line in Coconut source)
        == b"A")  #268 (line in Coconut source)
    assert _maybe(PCRE.makeRegexM("(")) == nothing  #270 (line in Coconut source)
    assert _maybe(PCRE.matchM(PCRE.makeRegex("(?<=a)x"), "ax", str)) == Just("x")  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pcre)  #257 (line in Coconut source)


def test_compat() -> None:  #274 (line in Coconut source)
    assert (  #275 (line in Coconut source)
        matchRegex(mkRegex("([a-z]+)=([0-9]+)"), "x a=1") == Just(["a", "1"])  #276 (line in Coconut source)
        and matchRegex(mkRegex("a"), "b") == nothing)  #277 (line in Coconut source)
    assert matchRegexAll(mkRegex("(b)c"), "abcd") == Just(("a", "bc", "d", ["b",]))  #279 (line in Coconut source)
    assert subRegex(mkRegex("([a-z]+)=([0-9]+)"), "a=1, b=2", r"\2:\1") == "1:a, 2:b"  #280 (line in Coconut source)
    assert (  #281 (line in Coconut source)
        subRegex(mkRegex("b+"), "abbc", r"[\0\\0]") == r"a[bb\0]c"  #282 (line in Coconut source)
        and subRegex(mkRegex("x"), "abc", "y") == "abc")  #283 (line in Coconut source)
    assert subRegex(mkRegex("^(.)"), "abc\ndef", r"|\1") == "|abc\n|def"  #285 (line in Coconut source)
    assert splitRegex(mkRegex(" *, *"), "one, two ,three") == ["one", "two", "three"]  #286 (line in Coconut source)
    assert (  #287 (line in Coconut source)
        splitRegex(mkRegex(","), ",a,") == ["", "a", ""]  #288 (line in Coconut source)
        and splitRegex(mkRegex(","), "") == [])  #289 (line in Coconut source)
    assert (  #291 (line in Coconut source)
        matchRegex(mkRegexWithOpts("^B", True, False), "a\nb") == Just([])  #292 (line in Coconut source)
        and matchRegex(mkRegexWithOpts("^b", False, True), "a\nb") == nothing)  #293 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_compat)  #274 (line in Coconut source)
