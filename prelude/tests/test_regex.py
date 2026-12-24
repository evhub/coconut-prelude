#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x45a09b86

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/tests/test_regex.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Text.Regex, and its Base, TDFA, Posix, and PCRE modules."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



import random  #3 (line in Coconut source)
import re  #4 (line in Coconut source)

if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.Text.Regex import PCRE  #8 (line in Coconut source)
from prelude.Text.Regex import Posix  #9 (line in Coconut source)
from prelude.Text.Regex import TDFA  #10 (line in Coconut source)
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
from prelude.Text.Regex.TDFA import _coconut_op_U3d_U7e  #16 (line in Coconut source)
from prelude.Text.Regex.TDFA import _coconut_op_U3d_U7e_U7e  #16 (line in Coconut source)
from prelude.Text.Regex.TDFA import CompOption  #17 (line in Coconut source)
from prelude.Text.Regex.TDFA import ExecOption  #17 (line in Coconut source)
from prelude.Text.Regex.TDFA import MatchResult  #17 (line in Coconut source)
from prelude.Text.Regex.TDFA import compile_  #17 (line in Coconut source)
from prelude.Text.Regex.TDFA import defaultExecOpt  #17 (line in Coconut source)
from prelude.Text.Regex.TDFA import getAllMatches  #17 (line in Coconut source)
from prelude.Text.Regex.TDFA import getAllSubmatches  #17 (line in Coconut source)
from prelude.Text.Regex.TDFA import getAllTextMatches  #17 (line in Coconut source)
from prelude.Text.Regex.TDFA import getAllTextSubmatches  #17 (line in Coconut source)
from prelude.Text.Regex.TDFA import makeRegex  #17 (line in Coconut source)
from prelude.Text.Regex.TDFA import makeRegexM  #17 (line in Coconut source)
from prelude.Text.Regex.TDFA import makeRegexOpts  #17 (line in Coconut source)
from prelude.Text.Regex.TDFA import matchAll  #17 (line in Coconut source)
from prelude.Text.Regex.TDFA import matchM  #17 (line in Coconut source)
from prelude.Text.Regex.TDFA import matchOnce  #17 (line in Coconut source)
from prelude.Text.Regex.TDFA import matchOnceText  #17 (line in Coconut source)
from prelude.tests.helpers import raised  #21 (line in Coconut source)

if TYPE_CHECKING:  #23 (line in Coconut source)
    Place = _coconut.TypeAliasType("Place", '_coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]')  # type: _coconut.typing.TypeAlias  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    Place = _coconut_type_alias('Place', '_coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]', _coconut.globals())  #23 (line in Coconut source)



def _places(pattern: str, s: str) -> _coconut.typing.Sequence[Place]:  #26 (line in Coconut source)
    """Where the first match and its groups are, as in AT&T's tests."""  #27 (line in Coconut source)
    return [(start, start + size) if start >= 0 else None for start, size in getAllSubmatches((_coconut_op_U3d_U7e)(s, pattern))]  #28 (line in Coconut source)


# From AT&T's testregex suite, which is about what POSIX says matches what:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_places)  #26 (line in Coconut source)


_basic: T.List[(_coconut.typing.Tuple[str, str, _coconut.typing.Sequence[Place]])] = [  #33 (line in Coconut source)
    ("abracadabra$", "abracadabracadabra", [(7, 18),]),  #34 (line in Coconut source)
    ("a...b", "abababbb", [(2, 7),]),  #35 (line in Coconut source)
    ("XXXXXX", "..XXXXXX", [(2, 8),]),  #36 (line in Coconut source)
    ("[]]", "]]a", [(0, 1),]),  #37 (line in Coconut source)
    ("[^]]", "]]a", [(2, 3),]),  #38 (line in Coconut source)
    (".*", "", [(0, 0),]),  #39 (line in Coconut source)
    ("^^", "", [(0, 0),]),  #40 (line in Coconut source)
    ("$$", "", [(0, 0),]),  #41 (line in Coconut source)
    ("a+a+a+", "xaaaay", [(1, 5),]),  #42 (line in Coconut source)
    ("(ab)", "zab", [(1, 3), (1, 3)]),  #43 (line in Coconut source)
    ("(a*)*", "a", [(0, 1), (0, 1)]),  #44 (line in Coconut source)
    ("(a*)*", "x", [(0, 0), (0, 0)]),  #45 (line in Coconut source)
    ("(a*)*", "aaaaaax", [(0, 6), (0, 6)]),  #46 (line in Coconut source)
    ("(a*)+", "aaaaaax", [(0, 6), (0, 6)]),  #47 (line in Coconut source)
    ("([ab]*)*", "ababab", [(0, 6), (0, 6)]),  #48 (line in Coconut source)
    ("([^b]*)*", "aaaaaab", [(0, 6), (0, 6)]),  #49 (line in Coconut source)
    ("((z)+|a)*", "zabcde", [(0, 2), (1, 2), None]),  #50 (line in Coconut source)
    ("(a|ab)(c|bcd)(d*)", "abcd", [(0, 4), (0, 2), (2, 3), (3, 4)]),  #51 (line in Coconut source)
    ("(ab|a)(bcd|c)(d*)", "abcd", [(0, 4), (0, 2), (2, 3), (3, 4)]),  #52 (line in Coconut source)
    ("(a*)(b|abc)", "abc", [(0, 3), (0, 0), (0, 3)]),  #53 (line in Coconut source)
    ("((..)|(.)){2}", "aaa", [(0, 3), (2, 3), None, (2, 3)]),  #54 (line in Coconut source)
    ("(a|ab|c|bcd)*(d*)", "ababcd", [(0, 6), (3, 6), (6, 6)]),  #55 (line in Coconut source)
    ("(..)*(...)*", "abcde", [(0, 5), (0, 2), (2, 5)]),  #56 (line in Coconut source)
    ("x{2,3}(y)?", "xxxxy", [(0, 3), None]),  #57 (line in Coconut source)
    ("(Ab|cD)*", "aBcD", [(0, 0), None]),  #58 (line in Coconut source)
    ("[[:upper:]]", "aB", [(1, 2),]),  #59 (line in Coconut source)
    ("[[.a.]-c[=x=]]+", "zabcxd", [(1, 5),]),  #60 (line in Coconut source)
    ("a{2}|b{0}c", "bcaa", [(1, 2),]),  #61 (line in Coconut source)
    ("[a-]+", "b-a", [(1, 3),]),  #62 (line in Coconut source)
    ("a|b|c|d|e|f|g", "xg", [(1, 2),]),  #63 (line in Coconut source)
    ("\\<w\\w*\\>", "aw wow", [(3, 6),]),  #64 (line in Coconut source)
    ("a{,2}", "xa{,2}", [(1, 6),])]  #65 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #33 (line in Coconut source)


def test_posix() -> None:  #69 (line in Coconut source)
    assert [(p, s, _places(p, s)) for p, s, places in _basic if _places(p, s) != places] == []  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_posix)  #69 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def _random_pattern(gen: random.Random, depth: int) -> str:  #73 (line in Coconut source)
    again = lambda: _random_pattern(gen, depth - 1)  #74 (line in Coconut source)
    _coconut_case_match_to_0 = gen.randrange(7 if depth else 2)  #75 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #76 (line in Coconut source)
    if TYPE_CHECKING:  #76 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #76 (line in Coconut source)
    _coconut_case_match_check_0 = True  #76 (line in Coconut source)
    if _coconut_case_match_check_0:  #76 (line in Coconut source)
        _coconut_case_match_check_0 = False  #76 (line in Coconut source)
        if not _coconut_case_match_check_0:  #76 (line in Coconut source)
            if _coconut_case_match_to_0 == 0:  #76 (line in Coconut source)
                _coconut_case_match_check_0 = True  #76 (line in Coconut source)

        if not _coconut_case_match_check_0:  #76 (line in Coconut source)
            if _coconut_case_match_to_0 == 1:  #76 (line in Coconut source)
                _coconut_case_match_check_0 = True  #76 (line in Coconut source)


    if _coconut_case_match_check_0 is True:  #76 (line in Coconut source)
        return _coconut_tail_call_of(gen.choice)(["a", "b", "ab", "[ab]"])  #76 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #77 (line in Coconut source)
        if TYPE_CHECKING:  #77 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #77 (line in Coconut source)
        if _coconut_case_match_to_0 == 2:  #77 (line in Coconut source)
            _coconut_case_match_check_0 = True  #77 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #77 (line in Coconut source)
            return f"({again()}|{again()})"  #77 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #78 (line in Coconut source)
        if TYPE_CHECKING:  #78 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #78 (line in Coconut source)
        if _coconut_case_match_to_0 == 3:  #78 (line in Coconut source)
            _coconut_case_match_check_0 = True  #78 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #78 (line in Coconut source)
            return f'({again()}){gen.choice(["*", "+", "?", "{2}", "{1,2}", "{0,2}", "{2,}"])}'  #78 (line in Coconut source)
    return again() + again()  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_random_pattern)  #73 (line in Coconut source)


def _expected(pattern: str, s: str) -> _coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]:  #82 (line in Coconut source)
    """The longest leftmost match, by trying them all."""  #83 (line in Coconut source)
    regex = re.compile(pattern)  #84 (line in Coconut source)
    return next(  #85 (line in Coconut source)
        ((i, j) for i in range(len(s) + 1) for j in range(len(s), i - 1, -1) if regex.fullmatch(s, i, j)), None)  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expected)  #82 (line in Coconut source)


def test_random_patterns() -> None:  #90 (line in Coconut source)
    gen = random.Random(1)  #91 (line in Coconut source)
    cases = [(_random_pattern(gen, 3), "".join(gen.choices("ab", k=gen.randrange(7)))) for _ in range(500)]  #92 (line in Coconut source)
    assert [(p, s) for p, s in cases if (_places(p, s)[:1] or [None,])[0] != _expected(p, s)] == []  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_random_patterns)  #90 (line in Coconut source)


def test_hard_patterns() -> None:  #96 (line in Coconut source)
    assert _places("(a*)*b", "a" * 300) == []  #97 (line in Coconut source)
    assert _places("(a|aa)+$", "a" * 300 + "b") == [] and _places("(a?){30}a{30}", "a" * 30)[0] == (0, 30)  #98 (line in Coconut source)
    assert len(getAllMatches((_coconut_op_U3d_U7e)("word " * 5000, "[a-z]+"))) == 5000  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_hard_patterns)  #96 (line in Coconut source)


def test_errors() -> None:  #102 (line in Coconut source)
    assert isinstance(compile_(CompOption(), defaultExecOpt, "(a"), Left)  #103 (line in Coconut source)
    assert "never" not in str(raised(lambda: makeRegex("*a"))) and "isn't a regular expression" in str(  #104 (line in Coconut source)
        raised(lambda: makeRegex("*a")))  #105 (line in Coconut source)
    assert "Text.Regex.PCRE" in str(raised(lambda: makeRegex("(a)\\1")))  #107 (line in Coconut source)
    assert "[:alhpa:]" in str(raised(lambda: makeRegex("[[:alhpa:]]")))  #108 (line in Coconut source)
    assert all((raised(lambda: makeRegex(p)) for p in ["a)", "[z-a]", "[]", "a{3,2}", "[a", "a|*"]))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_errors)  #102 (line in Coconut source)


def test_match_result() -> None:  #112 (line in Coconut source)
    result = (_coconut_op_U3d_U7e)("key = 12", "([a-z]+) *(=)")  #113 (line in Coconut source)
    start, m, rest, groups = result  #114 (line in Coconut source)
    assert (start, m, rest, groups) == ("", "key =", " 12", ["key", "="])  #115 (line in Coconut source)
    assert (result.mrMatch, result.mrSubList, elems(result.mrSubs)) == (m, groups, [m, *groups])  #116 (line in Coconut source)
    missing = (_coconut_op_U3d_U7e)("abc", "[0-9]")  #117 (line in Coconut source)
    assert result and not missing and list(missing) == ["abc", "", "", []]  #118 (line in Coconut source)
    assert getAllTextMatches((_coconut_op_U3d_U7e)("1, 2, 34", "[0-9]+")) == ["1", "2", "34"]  #119 (line in Coconut source)
    assert getAllMatches((_coconut_op_U3d_U7e)("1, 2, 34", "[0-9]+")) == [(0, 1), (3, 1), (6, 2)]  #120 (line in Coconut source)
    assert getAllTextSubmatches(result) == [m, *groups] and getAllTextSubmatches(missing) == [] == getAllSubmatches(  #121 (line in Coconut source)
        missing)  #122 (line in Coconut source)
    assert Just(m) == Just(((_coconut_op_U3d_U7e)("key = 12", "[a-z]+ =")).mrMatch) and result == ((_coconut_op_U3d_U7e)("key = 12", "([a-z]+) *(=)"))  #124 (line in Coconut source)
    assert ((_coconut_op_U3d_U7e)(b"\xff12", b"[0-9]+")).mrMatch == b"12" and getAllMatches((_coconut_op_U3d_U7e)(b"\xff1", b"[0-9]+")) == [(1, 1),]  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_match_result)  #112 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def _maybe(m: T.Any) -> T.Any:  #128 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(m, nothing)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe)  #128 (line in Coconut source)


def test_match_types() -> None:  #131 (line in Coconut source)
    regex = makeRegex("([a-z])([0-9])?")  #132 (line in Coconut source)
    s = "a1 b 2"  #133 (line in Coconut source)
    assert (TDFA.match(regex, s, bool), TDFA.match(regex, s, int), TDFA.match(regex, s, str)) == (True, 2, "a1")  #134 (line in Coconut source)
    assert TDFA.match(regex, s, T.List[T.List[str]]) == [["a1", "a", "1"], ["b", "b", ""]]  #135 (line in Coconut source)
    assert TDFA.match(regex, s) == MatchResult(regex, s) and TDFA.match(regex, "123", str) == ""  #136 (line in Coconut source)
    assert _maybe(matchM(regex, s, str)) == Just("a1") and _maybe(matchM(regex, "1", str)) == nothing  #137 (line in Coconut source)
    assert _maybe((_coconut_op_U3d_U7e_U7e)("a1", regex)) == Just(MatchResult(regex, "a1")) and _maybe((_coconut_op_U3d_U7e_U7e)("1", regex)) == nothing == _maybe(  #138 (line in Coconut source)
        makeRegexM("("))  #139 (line in Coconut source)
    assert show(matchAll(regex, "a")) == "[array (0,2) [(0,(0,1)),(1,(0,1)),(2,(-1,0))]]"  #141 (line in Coconut source)
    assert matchOnce(regex, "1") == nothing == matchOnceText(regex, "1")  #142 (line in Coconut source)
    _coconut_match_to_0 = matchOnceText(regex, "1b2c")  #143 (line in Coconut source)
    _coconut_match_check_0 = False  #143 (line in Coconut source)
    if TYPE_CHECKING:  #143 (line in Coconut source)
        _coconut_match_set_name_b = _coconut_sentinel  #143 (line in Coconut source)
        _coconut_match_set_name_texts = _coconut_sentinel  #143 (line in Coconut source)
        _coconut_match_set_name_a = _coconut_sentinel  #143 (line in Coconut source)
        b = _coconut_sentinel  #143 (line in Coconut source)
        texts = _coconut_sentinel  #143 (line in Coconut source)
        a = _coconut_sentinel  #143 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, Just):  #143 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #143 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #143 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[0]  #143 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 3):  #143 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_1[0]  #143 (line in Coconut source)
                _coconut_match_set_name_texts = _coconut_match_temp_1[1]  #143 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_1[2]  #143 (line in Coconut source)
                _coconut_match_check_0 = True  #143 (line in Coconut source)
    if _coconut_match_check_0:  #143 (line in Coconut source)
        b = _coconut_match_set_name_b  #143 (line in Coconut source)
        texts = _coconut_match_set_name_texts  #143 (line in Coconut source)
        a = _coconut_match_set_name_a  #143 (line in Coconut source)
    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #143 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'Just((b, texts, a)) = matchOnceText(regex, "1b2c")\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #143 (line in Coconut source)
    if _coconut_match_check_0 is False:  #143 (line in Coconut source)
        raise _coconut_MatchError('Just((b, texts, a)) = matchOnceText(regex, "1b2c")', _coconut_match_to_0)  #143 (line in Coconut source)

    assert (b, elems(texts), a) == ("1", [("b2", (1, 2)), ("b", (1, 1)), ("2", (2, 1))], "c")  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_match_types)  #131 (line in Coconut source)


def test_options() -> None:  #147 (line in Coconut source)
    find = lambda options, p, s: getAllTextMatches(MatchResult(makeRegexOpts(options, defaultExecOpt, p), s))  #148 (line in Coconut source)
    s = "One\none\ntwo"  #149 (line in Coconut source)
    assert find(CompOption(caseSensitive=False), "^one$", s) == ["One", "one"]  #150 (line in Coconut source)
    assert find(CompOption(multiline=False), "^one.*", s) == [] and find(CompOption(multiline=False), "[^x]+", s) == [  #151 (line in Coconut source)
        s,]  #152 (line in Coconut source)
    assert find(CompOption(), "[^x]+", s) == s.split("\n")  #154 (line in Coconut source)
    assert getAllSubmatches(MatchResult(makeRegexOpts(CompOption(), ExecOption(False), "(a)"), "a")) == [(0, 1),]  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_options)  #147 (line in Coconut source)


def test_basic_regular_expressions() -> None:  #158 (line in Coconut source)
    find = lambda p, s: getAllTextSubmatches(MatchResult(Posix.makeRegexOpts(Posix.compBlank, Posix.execBlank, p), s))  #159 (line in Coconut source)
    assert find("\\(a*\\)b$", "aab") == ["aab", "aa"] and find("*a+(b|c)", "*a+(b|c)") == ["*a+(b|c)",]  #160 (line in Coconut source)
    assert find("a\\{2\\}", "aaa") == ["aa",] and find("a^b$c", "a^b$c") == ["a^b$c",] and find("a\\|b", "b") == ["b",]  #161 (line in Coconut source)
    comp = Posix.compExtended | Posix.compIgnoreCase | Posix.compNoSub  #162 (line in Coconut source)
    assert getAllTextSubmatches(MatchResult(Posix.makeRegexOpts(comp, Posix.execBlank, "(A)"), "a")) == ["a",]  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_basic_regular_expressions)  #158 (line in Coconut source)


def test_pcre() -> None:  #166 (line in Coconut source)
    html = "<b>one</b> <b>two</b>"  #167 (line in Coconut source)
    regex = PCRE.makeRegex("<b>(.*?)</b>")  #168 (line in Coconut source)
    assert MatchResult(regex, html).mrSubList == ["one",] and PCRE.match(regex, html, list) == [  #169 (line in Coconut source)
        ["<b>one</b>", "one"], ["<b>two</b>", "two"]]  #170 (line in Coconut source)
    assert PCRE.match(PCRE.makeRegex(r"(a)|(b)\2"), "bb", list) == [["bb", "", "b"],]  #172 (line in Coconut source)
    assert PCRE.match(PCRE.makeRegexOpts(PCRE.compCaseless, PCRE.execBlank, b"a|ab"), b"AB", bytes) == b"A"  #173 (line in Coconut source)
    assert _maybe(PCRE.makeRegexM("(")) == nothing  #174 (line in Coconut source)
    assert _maybe(PCRE.matchM(PCRE.makeRegex("(?<=a)x"), "ax", str)) == Just("x")  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pcre)  #166 (line in Coconut source)


def test_compat() -> None:  #178 (line in Coconut source)
    assert (  #179 (line in Coconut source)
        matchRegex(mkRegex("([a-z]+)=([0-9]+)"), "x a=1") == Just(["a", "1"])  #180 (line in Coconut source)
        and matchRegex(mkRegex("a"), "b") == nothing)  #181 (line in Coconut source)
    assert matchRegexAll(mkRegex("(b)c"), "abcd") == Just(("a", "bc", "d", ["b",]))  #183 (line in Coconut source)
    assert subRegex(mkRegex("([a-z]+)=([0-9]+)"), "a=1, b=2", r"\2:\1") == "1:a, 2:b"  #184 (line in Coconut source)
    assert subRegex(mkRegex("b+"), "abbc", r"[\0\\0]") == r"a[bb\0]c" and subRegex(mkRegex("x"), "abc", "y") == "abc"  #185 (line in Coconut source)
    assert subRegex(mkRegex("^(.)"), "abc\ndef", r"|\1") == "|abc\n|def"  #186 (line in Coconut source)
    assert splitRegex(mkRegex(" *, *"), "one, two ,three") == ["one", "two", "three"]  #187 (line in Coconut source)
    assert splitRegex(mkRegex(","), ",a,") == ["", "a", ""] and splitRegex(mkRegex(","), "") == []  #188 (line in Coconut source)
    assert (  #189 (line in Coconut source)
        matchRegex(mkRegexWithOpts("^B", True, False), "a\nb") == Just([])  #190 (line in Coconut source)
        and matchRegex(mkRegexWithOpts("^b", False, True), "a\nb") == nothing)  #191 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_compat)  #178 (line in Coconut source)
