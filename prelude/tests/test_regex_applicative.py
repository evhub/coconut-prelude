#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xda422ae5

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_regex_applicative.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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

import itertools  #1 (line in Coconut source)
import re as _re  #2 (line in Coconut source)
import pytest  #3 (line in Coconut source)

from prelude import Just  #5 (line in Coconut source)
from prelude import maybe  #5 (line in Coconut source)
from prelude import empty  #5 (line in Coconut source)
from prelude import nothing  #5 (line in Coconut source)
from prelude import pure  #5 (line in Coconut source)
from prelude import _coconut_op_U3c_U24_U3e  #5 (line in Coconut source)
from prelude import _coconut_op_U3c_U24  #5 (line in Coconut source)
from prelude import _coconut_op_U3c_U2a_U3e  #5 (line in Coconut source)
from prelude import _coconut_op_U3c_U2a  #5 (line in Coconut source)
from prelude import _coconut_op_U2a_U3e  #5 (line in Coconut source)
from prelude import _coconut_op_U3c_U7c_U3e  #5 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #5 (line in Coconut source)
from prelude.Data.Maybe import maybeToList  #19 (line in Coconut source)
from prelude.Text.Regex.Applicative import Greedy  #20 (line in Coconut source)
from prelude.Text.Regex.Applicative import NonGreedy  #20 (line in Coconut source)
from prelude.Text.Regex.Applicative import anySym  #20 (line in Coconut source)
from prelude.Text.Regex.Applicative import comap  #20 (line in Coconut source)
from prelude.Text.Regex.Applicative import few  #20 (line in Coconut source)
from prelude.Text.Regex.Applicative import findFirstInfix  #20 (line in Coconut source)
from prelude.Text.Regex.Applicative import findFirstPrefix  #20 (line in Coconut source)
from prelude.Text.Regex.Applicative import findFirstPrefixWithUncons  #20 (line in Coconut source)
from prelude.Text.Regex.Applicative import findLongestInfix  #20 (line in Coconut source)
from prelude.Text.Regex.Applicative import findLongestPrefix  #20 (line in Coconut source)
from prelude.Text.Regex.Applicative import findLongestPrefixWithUncons  #20 (line in Coconut source)
from prelude.Text.Regex.Applicative import findShortestInfix  #20 (line in Coconut source)
from prelude.Text.Regex.Applicative import findShortestPrefix  #20 (line in Coconut source)
from prelude.Text.Regex.Applicative import findShortestPrefixWithUncons  #20 (line in Coconut source)
from prelude.Text.Regex.Applicative import many  #20 (line in Coconut source)
from prelude.Text.Regex.Applicative import match  #20 (line in Coconut source)
from prelude.Text.Regex.Applicative import msym  #20 (line in Coconut source)
from prelude.Text.Regex.Applicative import optional  #20 (line in Coconut source)
from prelude.Text.Regex.Applicative import psym  #20 (line in Coconut source)
from prelude.Text.Regex.Applicative import reFoldl  #20 (line in Coconut source)
from prelude.Text.Regex.Applicative import replace  #20 (line in Coconut source)
from prelude.Text.Regex.Applicative import some  #20 (line in Coconut source)
from prelude.Text.Regex.Applicative import string  #20 (line in Coconut source)
from prelude.Text.Regex.Applicative import sym  #20 (line in Coconut source)
from prelude.Text.Regex.Applicative import withMatched  #20 (line in Coconut source)
from prelude.Text.Regex.Applicative import _coconut_op_U3d_U7e  #47 (line in Coconut source)
from prelude.Text.Regex.Applicative.Common import decimal  #48 (line in Coconut source)
from prelude.Text.Regex.Applicative.Common import digit  #48 (line in Coconut source)
from prelude.Text.Regex.Applicative.Common import hexDigit  #48 (line in Coconut source)
from prelude.Text.Regex.Applicative.Common import hexadecimal  #48 (line in Coconut source)
from prelude.Text.Regex.Applicative.Common import signed  #48 (line in Coconut source)
from prelude.Witherable import mapMaybe  #55 (line in Coconut source)

a, b, c = sym("a"), sym("b"), sym("c")  #57 (line in Coconut source)
short_or_long = (_coconut_op_U3c_U7c_U3e)(string("a"), string("ab"))  #58 (line in Coconut source)
long_or_short = (_coconut_op_U3c_U7c_U3e)(string("ab"), string("a"))  #59 (line in Coconut source)


@pytest.mark.parametrize(  #62 (line in Coconut source)
    "find, regex, text, expected", [  #63 (line in Coconut source)
        (findFirstPrefix, short_or_long, "abc", ("a", "bc")),  #65 (line in Coconut source)
        (findFirstPrefix, long_or_short, "abc", ("ab", "c")),  #66 (line in Coconut source)
        (findLongestPrefix, short_or_long, "abc", ("ab", "c")),  #67 (line in Coconut source)
        (findLongestPrefix, long_or_short, "abc", ("ab", "c")),  #68 (line in Coconut source)
        (findShortestPrefix, short_or_long, "abc", ("a", "bc")),  #69 (line in Coconut source)
        (findShortestPrefix, long_or_short, "abc", ("a", "bc")),  #70 (line in Coconut source)
        (findFirstInfix, short_or_long, "tabc", ("t", "a", "bc")),  #71 (line in Coconut source)
        (findFirstInfix, long_or_short, "tabc", ("t", "ab", "c")),  #72 (line in Coconut source)
        (findLongestInfix, short_or_long, "tabc", ("t", "ab", "c")),  #73 (line in Coconut source)
        (findLongestInfix, long_or_short, "tabc", ("t", "ab", "c")),  #74 (line in Coconut source)
        (findLongestInfix, string("bc"), "tabc", ("ta", "bc", "")),  #75 (line in Coconut source)
        (findShortestInfix, short_or_long, "tabc", ("t", "a", "bc")),  #76 (line in Coconut source)
        (findShortestInfix, long_or_short, "tabc", ("t", "a", "bc")),  #77 (line in Coconut source)
        (findShortestInfix, string("bc"), "tabc", ("ta", "bc", "")),  #78 (line in Coconut source)
        (findLongestInfix, some(b), "abbaabbb", ("a", ["b", "b"], "aabbb"))])  #79 (line in Coconut source)
def test_finding(find, regex, text, expected):  #82 (line in Coconut source)
    assert find(regex, text) == Just(expected)  #83 (line in Coconut source)



def test_not_finding():  #86 (line in Coconut source)
    finds = [findFirstPrefix, findLongestPrefix, findShortestPrefix]  #87 (line in Coconut source)
    assert [find(string("bc"), "abc") for find in finds] == [nothing,] * 3  #88 (line in Coconut source)
    assert ([  #89 (line in Coconut source)
            find(string("bd"), "abc")  #91 (line in Coconut source)
            for find in (findFirstInfix, findLongestInfix, findShortestInfix)]  #92 (line in Coconut source)
        == [nothing,] * 3)  #94 (line in Coconut source)



def test_uncons():  #98 (line in Coconut source)
    @_coconut_tco  #99 (line in Coconut source)
    def uncons(xs):  #99 (line in Coconut source)
        if xs:  #99 (line in Coconut source)
            return _coconut_tail_call_of(Just)((xs[0], xs[1:]))  #99 (line in Coconut source)
        return nothing  #99 (line in Coconut source)

    assert findFirstPrefixWithUncons(uncons, withMatched(many(a)), "aab") == Just(  #100 (line in Coconut source)
        ((["a", "a"], ["a", "a"]), "b"))  #101 (line in Coconut source)
    assert findLongestPrefixWithUncons(uncons, short_or_long, "abc") == Just(("ab", "c"))  #103 (line in Coconut source)
    assert findShortestPrefixWithUncons(uncons, long_or_short, "abc") == Just(  #104 (line in Coconut source)
        ("a", "bc"))  #105 (line in Coconut source)



@pytest.mark.parametrize(  #109 (line in Coconut source)
    "regex, text, expected", [  #110 (line in Coconut source)
        ((_coconut_op_U3c_U7c_U3e)(((_coconut_op_U3c_U24)("x", string("a"))), ((_coconut_op_U3c_U24)("y", string("ab")))), "tabc", "tyc"),  #112 (line in Coconut source)
        ((_coconut_op_U3c_U24)("x", string("bc")), "tabc", "tax"),  #113 (line in Coconut source)
        ((_coconut_op_U3c_U7c_U3e)(((_coconut_op_U3c_U24)("y", string("a"))), ((_coconut_op_U3c_U24)("x", string("ab")))), "tacabc", "tycxc"),  #114 (line in Coconut source)
        ((_coconut_op_U3c_U24)("-", many(a)), "baac", "-b--c-"),  #115 (line in Coconut source)
        ((_coconut_op_U3c_U24_U3e)((lambda xs: "".join(reversed(xs))), some(psym(((lambda _coconut_obj: _coconut_obj.isalpha()) if TYPE_CHECKING else _coconut.operator.methodcaller("isalpha"))))), "abc, de", "cba, ed")])  #116 (line in Coconut source)
def test_replace(regex, text, expected):  #119 (line in Coconut source)
    assert replace(regex, text) == expected  #120 (line in Coconut source)



def test_replace_in_lists():  #123 (line in Coconut source)
    assert replace((_coconut_op_U3c_U24)([0,], some(sym(1))), [1, 1, 2, 1]) == [0, 2, 0]  #124 (line in Coconut source)



def test_results():  #127 (line in Coconut source)
    assignment = (_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U2a)((_coconut_op_U3c_U24_U3e)(_coconut_partial(_coconut_partial, (_coconut_comma_op)), ((_coconut_op_U3c_U24_U3e)("".join, many(psym(((lambda _coconut_obj: _coconut_obj.isalpha()) if TYPE_CHECKING else _coconut.operator.methodcaller("isalpha"))))))), sym("=")), decimal)  #128 (line in Coconut source)
    assert (_coconut_op_U3d_U7e)("x=12", assignment) == Just(("x", 12))  #129 (line in Coconut source)
    assert (_coconut_op_U3d_U7e)("x=12;", assignment) == nothing and (_coconut_op_U3d_U7e)("", assignment) == nothing  #130 (line in Coconut source)
    assert (_coconut_op_U3d_U7e)("ab", ((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U24_U3e)(_coconut_partial(_coconut_partial, (_coconut_comma_op)), optional(a)), b))) == Just((Just("a"), "b"))  #131 (line in Coconut source)
    assert (_coconut_op_U3d_U7e)("b", ((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U24_U3e)(_coconut_partial(_coconut_partial, (_coconut_comma_op)), optional(a)), b))) == Just((nothing, "b"))  #132 (line in Coconut source)
    # what's repeated can match nothing, but that isn't repeated
    assert (_coconut_op_U3d_U7e)("aab", ((_coconut_op_U3c_U2a)(many((_coconut_op_U3c_U7c_U3e)(a, pure("-"))), b))) == Just(["a", "a"])  #134 (line in Coconut source)
    assert (_coconut_op_U3d_U7e)("aab", ((_coconut_op_U3c_U2a)(few((_coconut_op_U3c_U7c_U3e)(a, empty)), b))) == Just(["a", "a"])  #135 (line in Coconut source)
    assert match((_coconut_op_U3c_U2a)(few(a), many(a)), "aaa") == Just([])  #136 (line in Coconut source)
    assert match((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U24_U3e)(_coconut_partial(_coconut_partial, (_coconut_comma_op)), many(a)), many(a)), "aaa") == Just((["a",] * 3, []))  #137 (line in Coconut source)
    assert match((_coconut_op_U3c_U3e)(string("ab"), string("cd")), "abcd") == Just("abcd")  #138 (line in Coconut source)
    total = reFoldl(Greedy(), lambda n, x: n + x, 0, digit)  #139 (line in Coconut source)
    assert match(total, "123") == Just(6)  #140 (line in Coconut source)
    assert (  #141 (line in Coconut source)
        findFirstPrefix(reFoldl(NonGreedy(), lambda n, x: n + x, 0, digit), "123")  #142 (line in Coconut source)
        == Just((0, "123")))  #143 (line in Coconut source)



def test_symbols():  #147 (line in Coconut source)
    # of any type
    evens = msym(lambda n: Just(n // 2) if n % 2 == 0 else nothing)  #149 (line in Coconut source)
    assert match(many(evens), [2, 4, 6]) == Just([1, 2, 3])  #150 (line in Coconut source)
    assert match(many(evens), [2, 3]) == nothing  #151 (line in Coconut source)
    assert (  #152 (line in Coconut source)
        match(comap(((lambda _coconut_obj: _coconut_obj.lower()) if TYPE_CHECKING else _coconut.operator.methodcaller("lower")), (_coconut_op_U3c_U2a)(string("ab"), withMatched(many(anySym)))), "ABC")  #153 (line in Coconut source)
        == Just("ab"))  #154 (line in Coconut source)
    assert match(comap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), withMatched(some(sym(1)))), (0, 0)) == Just(  #156 (line in Coconut source)
        ([1, 1], [1, 1]))  #157 (line in Coconut source)



def test_matched():  #161 (line in Coconut source)
    pieces = withMatched(many((_coconut_op_U3c_U7c_U3e)(string("a"), string("ba"))))  #162 (line in Coconut source)
    results = [  #163 (line in Coconut source)
        (text, (_coconut_op_U3d_U7e)(text, pieces))  #164 (line in Coconut source)
        for n in range(6)  #165 (line in Coconut source)
        for text in map("".join, itertools.product("ab", repeat=n))]  #166 (line in Coconut source)
    assert any((found == nothing for _, found in results))  #168 (line in Coconut source)
    assert all(  #169 (line in Coconut source)
        ("".join(x) == ys == text  #170 (line in Coconut source)
        for text, found in results  #171 (line in Coconut source)
        for x, ys in maybeToList(found)))  #172 (line in Coconut source)
    assert findLongestInfix(withMatched(decimal), "a 12 b") == Just(  #174 (line in Coconut source)
        ("a ", (12, "12"), " b"))  #175 (line in Coconut source)



def test_maybes():  #179 (line in Coconut source)
    if TYPE_CHECKING:  #180 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(Just(x) if x == y else nothing) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #181 (line in Coconut source)
    else:  #180 (line in Coconut source)
        @_coconut_tco  #180 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #180 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #180 (line in Coconut source)
            if TYPE_CHECKING:  #180 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #180 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #180 (line in Coconut source)
                x = _coconut.unmatched  #181 (line in Coconut source)
                y = _coconut.unmatched  #181 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #181 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #180 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #180 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #180 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #180 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #180 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #180 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #180 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_0[1]  #180 (line in Coconut source)
            if _coconut_match_kwargs:  #180 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #180 (line in Coconut source)
            x = _coconut_match_set_name_x  #180 (line in Coconut source)
            y = _coconut_match_set_name_y  #180 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #180 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #180 (line in Coconut source)
            if x == y:  #181 (line in Coconut source)
                return _coconut_tail_call_of(Just)(x)  #181 (line in Coconut source)
            return nothing  #181 (line in Coconut source)

    double = mapMaybe(  #180 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(Just(x) if x == y else nothing) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), (_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U24_U3e)(_coconut_partial(_coconut_partial, (_coconut_comma_op)), anySym), anySym))  #181 (line in Coconut source)
    assert (_coconut_op_U3d_U7e)("aa", double) == Just("a") and (_coconut_op_U3d_U7e)("ab", double) == nothing  #183 (line in Coconut source)
    assert findFirstInfix(double, "abccd") == Just(("ab", "c", "d"))  #184 (line in Coconut source)
    # only the results that are needed are made
    assert (_coconut_op_U3d_U7e)("ab", ((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U24_U3e)((lambda x: 1 // 0), ((_coconut_op_U2a_U3e)(a, c))), string("ab")))) == Just("ab")  #186 (line in Coconut source)



@pytest.mark.parametrize(  #189 (line in Coconut source)
    "regex, pattern", [  #190 (line in Coconut source)
        ((_coconut_op_U2a_U3e)(many(a), b), "a*b"),  #192 (line in Coconut source)
        ((_coconut_op_U2a_U3e)(many((_coconut_op_U3c_U7c_U3e)(a, b)), c), "(a|b)*c"),  #193 (line in Coconut source)
        ((_coconut_op_U3c_U2a)(many((_coconut_op_U3c_U7c_U3e)(string("ab"), a)), optional(b)), "(ab|a)*b?"),  #194 (line in Coconut source)
        ((_coconut_op_U3c_U2a)(some((_coconut_op_U2a_U3e)(some(a), optional(c))), b), "(a+c?)+b"),  #195 (line in Coconut source)
        ((_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(few(anySym), string("ba")), many(c)), "(.*?)bac*"),  #196 (line in Coconut source)
        (many((_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(a, many(b)), c)), "(ab*c)*")])  #197 (line in Coconut source)
def test_against_re(regex, pattern):  #200 (line in Coconut source)
    texts = [  #201 (line in Coconut source)
        text  #202 (line in Coconut source)
        for n in range(7)  #203 (line in Coconut source)
        for text in map("".join, itertools.product("abc", repeat=n))]  #204 (line in Coconut source)
    assert [t for t in texts if match(regex, t) != nothing] == [  #206 (line in Coconut source)
        t for t in texts if _re.fullmatch(pattern, t)]  #207 (line in Coconut source)

    # an earlier alternative is preferred in the same way
    @_coconut_tco  #211 (line in Coconut source)
    def ours(text):  #211 (line in Coconut source)
        if TYPE_CHECKING:  #211 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((before, here)) for [before, _coconut_lambda_arg_0_1, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [_coconut_wildcard, here] in ((_coconut_lambda_arg_0_1,) if _coconut.isinstance(_coconut_lambda_arg_0_1, _coconut.abc.Iterable) else ())][0]))  #213 (line in Coconut source)
        else:  #211 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #211 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #211 (line in Coconut source)
                if TYPE_CHECKING:  #211 (line in Coconut source)
                    _coconut_match_set_name_before = _coconut.unmatched  #211 (line in Coconut source)
                    _coconut_match_set_name_here = _coconut.unmatched  #211 (line in Coconut source)
                    before = _coconut.unmatched  #213 (line in Coconut source)
                    here = _coconut.unmatched  #213 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #211 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #211 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #211 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((before, (_, here), _))', _coconut_match_args, _coconut_match_kwargs)  #211 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #211 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 3)):  #211 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((before, (_, here), _))', _coconut_match_args, _coconut_match_kwargs)  #211 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_temp_1[0]  #211 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_temp_1[1]  #211 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #211 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((before, (_, here), _))', _coconut_match_args, _coconut_match_kwargs)  #211 (line in Coconut source)
                _coconut_match_set_name_here = _coconut_match_temp_2[1]  #211 (line in Coconut source)
                if _coconut_match_kwargs:  #211 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((before, (_, here), _))', _coconut_match_args, _coconut_match_kwargs)  #211 (line in Coconut source)
                before = _coconut_match_set_name_before  #211 (line in Coconut source)
                here = _coconut_match_set_name_here  #211 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #211 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((before, (_, here), _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #211 (line in Coconut source)
                return (before, here)  #213 (line in Coconut source)

        return _coconut_tail_call_of(maybe)(None,  #211 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([((before, here)) for [before, _coconut_lambda_arg_0_1, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [_coconut_wildcard, here] in ((_coconut_lambda_arg_0_1,) if _coconut.isinstance(_coconut_lambda_arg_0_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)),  #213 (line in Coconut source)
            findFirstInfix(withMatched(regex), text))  #214 (line in Coconut source)


    def theirs(text):  #217 (line in Coconut source)
        found = _re.search(pattern, text)  #218 (line in Coconut source)
        return (text[:found.start()], found[0]) if found else None  #219 (line in Coconut source)


    assert [ours(t) for t in texts] == [theirs(t) for t in texts]  #221 (line in Coconut source)



def test_long():  #224 (line in Coconut source)
    assert match(many((_coconut_op_U3c_U7c_U3e)(a, b)), "ab" * 5000) == Just(["a", "b"] * 5000)  #225 (line in Coconut source)
    assert match(string("ab" * 5000), "ab" * 5000) == Just("ab" * 5000)  #226 (line in Coconut source)
    # (this takes time that doubles with each a, if it's done by backtracking)
    assert match((_coconut_op_U2a_U3e)(many(many(a)), b), "a" * 200) == nothing  #228 (line in Coconut source)



def test_common():  #231 (line in Coconut source)
    assert (  #232 (line in Coconut source)
        match(signed(decimal), "-120") == Just(-120)  #233 (line in Coconut source)
        and match(signed(decimal), "+7") == Just(7))  #234 (line in Coconut source)
    assert (  #236 (line in Coconut source)
        match(signed(hexadecimal), "fF") == Just(255) and match(hexDigit, "g") == nothing)  #237 (line in Coconut source)
    assert match(decimal, "") == nothing  #239 (line in Coconut source)
