#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6da06217

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_small_text.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Text.Numeral.Roman, Text.Fuzzy, Data.Duration, and Web.Hashids."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



import pytest  #3 (line in Coconut source)

from prelude.base.types import Just  #5 (line in Coconut source)
from prelude.base.types import nothing  #5 (line in Coconut source)
from prelude.Data.Duration import approximativeDuration  #6 (line in Coconut source)
from prelude.Data.Duration import day  #6 (line in Coconut source)
from prelude.Data.Duration import getDays  #6 (line in Coconut source)
from prelude.Data.Duration import getHours  #6 (line in Coconut source)
from prelude.Data.Duration import getMinutes  #6 (line in Coconut source)
from prelude.Data.Duration import getMs  #6 (line in Coconut source)
from prelude.Data.Duration import getSeconds  #6 (line in Coconut source)
from prelude.Data.Duration import getYears  #6 (line in Coconut source)
from prelude.Data.Duration import hour  #6 (line in Coconut source)
from prelude.Data.Duration import humanReadableDuration  #6 (line in Coconut source)
from prelude.Data.Duration import minute  #6 (line in Coconut source)
from prelude.Data.Duration import ms  #6 (line in Coconut source)
from prelude.Data.Duration import oneSecond  #6 (line in Coconut source)
from prelude.Data.Duration import year  #6 (line in Coconut source)
import prelude.Text.Fuzzy as Fuzzy  #22 (line in Coconut source)
from prelude.Text.Numeral.Roman import convertFrom  #23 (line in Coconut source)
from prelude.Text.Numeral.Roman import convertTo  #23 (line in Coconut source)
from prelude.Text.Numeral.Roman import fromRoman  #23 (line in Coconut source)
from prelude.Text.Numeral.Roman import mkNumConfig  #23 (line in Coconut source)
from prelude.Text.Numeral.Roman import modernRoman  #23 (line in Coconut source)
from prelude.Text.Numeral.Roman import simpleRoman  #23 (line in Coconut source)
from prelude.Text.Numeral.Roman import toRoman  #23 (line in Coconut source)
from prelude.Web.Hashids import createHashidsContext  #26 (line in Coconut source)
from prelude.Web.Hashids import decode  #26 (line in Coconut source)
from prelude.Web.Hashids import decodeHexUsingSalt  #26 (line in Coconut source)
from prelude.Web.Hashids import decodeUsingSalt  #26 (line in Coconut source)
from prelude.Web.Hashids import encode  #26 (line in Coconut source)
from prelude.Web.Hashids import encodeHexUsingSalt  #26 (line in Coconut source)
from prelude.Web.Hashids import encodeList  #26 (line in Coconut source)
from prelude.Web.Hashids import encodeListUsingSalt  #26 (line in Coconut source)
from prelude.Web.Hashids import encodeUsingSalt  #26 (line in Coconut source)
from prelude.Web.Hashids import hashidsMinimum  #26 (line in Coconut source)
from prelude.Web.Hashids import hashidsSimple  #26 (line in Coconut source)
from prelude.tests.helpers import raised  #39 (line in Coconut source)


# Text.Numeral.Roman:


def test_roman():  #45 (line in Coconut source)
    assert [toRoman(n) for n in (0, 1, 4, 9, 1984, 3999)] == [  #46 (line in Coconut source)
        "", "I", "IV", "IX", "MCMLXXXIV", "MMMCMXCIX"]  #47 (line in Coconut source)
    assert [fromRoman(toRoman(n)) for n in range(1200)] == [Just(n) for n in range(1200)]  #49 (line in Coconut source)
    assert [fromRoman(s) for s in ("IIII", "IC", "abc", "XM", "VX")] == [nothing,] * 5  #50 (line in Coconut source)
    assert convertTo(simpleRoman, 1984) == "MDCCCCLXXXIIII"  #51 (line in Coconut source)
    assert convertFrom(simpleRoman, "IIII") == Just(4)  #52 (line in Coconut source)
    assert fromRoman("M" * 5000) == Just(5000000) and toRoman(-3) == ""  #53 (line in Coconut source)



def test_other_numerals():  #56 (line in Coconut source)
    tallies = mkNumConfig([0,], ["|",], [(["+",], 5),])  #57 (line in Coconut source)
    assert convertTo(tallies, 7) == ["+", "|", "|"] and convertTo(tallies, 0) == [0,]  #58 (line in Coconut source)
    assert (  #59 (line in Coconut source)
        convertFrom(tallies, ["+", "|"]) == Just(6)  #60 (line in Coconut source)
        and convertFrom(tallies, []) == nothing)  #61 (line in Coconut source)
    assert convertTo(modernRoman._replace(ncZero="N"), 0) == "N"  #63 (line in Coconut source)
    assert raised(lambda: convertTo(modernRoman, 1.5)) is not None  #64 (line in Coconut source)


# Text.Fuzzy:



def test_fuzzy():  #70 (line in Coconut source)
    assert Fuzzy.match("fnt", "infinite") == Just(Fuzzy.Fuzzy("infinite", "infinite", 3))  #71 (line in Coconut source)
    assert Fuzzy.match("hsk", ("Haskell", 1995), "<", ">", _coconut.operator.itemgetter((0))) == Just(  #72 (line in Coconut source)
        Fuzzy.Fuzzy(("Haskell", 1995), "<H>a<s><k>ell", 5))  #73 (line in Coconut source)
    languages = [("Standard ML", 1990), ("OCaml", 1996), ("Scala", 2003)]  #75 (line in Coconut source)
    assert [  #76 (line in Coconut source)
        (x.rendered, x.score) for x in Fuzzy.filter("ML", languages, "<", ">", _coconut.operator.itemgetter((0)))  #77 (line in Coconut source)
        ] == [("Standard <M><L>", 4), ("OCa<m><l>", 4)]  #78 (line in Coconut source)
    assert [  #79 (line in Coconut source)
        x.rendered for x in Fuzzy.filter("ML", languages, "<", ">", _coconut.operator.itemgetter((0)), True)  #80 (line in Coconut source)
        ] == ["Standard <M><L>",]  #81 (line in Coconut source)
    names = ["vim", "emacs", "virtual machine"]  #82 (line in Coconut source)
    assert Fuzzy.simpleFilter("vm", names) == ["vim", "virtual machine"]  #83 (line in Coconut source)
    assert Fuzzy.test("brd", "bread") and not Fuzzy.test("bread", "brd")  #84 (line in Coconut source)
    assert Fuzzy.test("", "") and not Fuzzy.test("a", "")  #85 (line in Coconut source)


# Data.Duration:



def test_duration():  #91 (line in Coconut source)
    assert humanReadableDuration(1002012.002) == "11 days 14 hours 20 min 12s 2ms"  #92 (line in Coconut source)
    assert humanReadableDuration(4 * hour + 2 * minute + 3 * ms) == "4 hours 2 min 3ms"  #93 (line in Coconut source)
    one = 4 * hour + 2 * minute + 3 * ms  #94 (line in Coconut source)
    two = 8 * hour + 33 * minute + 5 * oneSecond  #95 (line in Coconut source)
    assert humanReadableDuration(4 * one + 2 * two) == "1 day 9 hours 14 min 10s 12ms"  #96 (line in Coconut source)
    assert humanReadableDuration(year + 2 * day) == "1 year 2 days"  #97 (line in Coconut source)
    assert [humanReadableDuration(n) for n in (0, 0.0005, -5)] == ["", "", ""]  #98 (line in Coconut source)
    assert [approximativeDuration(n) for n in (0, 1.5, 7200, 2 * year)] == [  #99 (line in Coconut source)
        "0ms", "1s", "2 hours", "2 years"]  #100 (line in Coconut source)
    assert [  #102 (line in Coconut source)
        f(2 * year) for f in (getMs, getSeconds, getMinutes, getHours, getDays, getYears)  #103 (line in Coconut source)
        ] == [63072000000, 63072000, 1051200, 17520, 730, 2]  #104 (line in Coconut source)


# Web.Hashids (the expected values are the reference implementations'):



def test_hashids():  #110 (line in Coconut source)
    salt = b"this is my salt"  #111 (line in Coconut source)
    assert encodeListUsingSalt(salt, [1, 2, 3]) == b"laHquq"  #112 (line in Coconut source)
    assert encodeUsingSalt(salt, 12345) == b"NkK9"  #113 (line in Coconut source)
    assert encodeListUsingSalt(salt, [683, 94108, 123, 5]) == b"aBMswoO2UB3Sj"  #114 (line in Coconut source)
    assert encode(hashidsMinimum(salt, 8), 1) == b"gB0NV05e"  #115 (line in Coconut source)
    hexadecimal = createHashidsContext(salt, 0, "0123456789abcdef")  #116 (line in Coconut source)
    assert encodeList(hexadecimal, [1234567,]) == b"b332db5"  #117 (line in Coconut source)
    assert encodeListUsingSalt(salt, [5, 5, 5, 5]) == b"1Wc8cwcE"  #118 (line in Coconut source)
    assert encodeHexUsingSalt(salt, "FA") == b"lzY"  #119 (line in Coconut source)
    assert encodeHexUsingSalt(salt, "xyz") == b"" == encodeHexUsingSalt(salt, "")  #120 (line in Coconut source)
    assert (  #121 (line in Coconut source)
        decodeHexUsingSalt(salt, encodeHexUsingSalt(salt, "deadBEEF" * 5))  #122 (line in Coconut source)
        == "deadbeef" * 5)  #123 (line in Coconut source)



@pytest.mark.parametrize("least", [0, 5, 20, 100])  #127 (line in Coconut source)
def test_hashids_decode(least):  #128 (line in Coconut source)
    context = hashidsMinimum(b"pepper", least)  #129 (line in Coconut source)
    lists = [[0,], [1, 2, 3], [0, 0, 0], [2**63 - 1,], list(range(30)), [99,] * 7]  #130 (line in Coconut source)
    texts = [encodeList(context, xs) for xs in lists]  #131 (line in Coconut source)
    assert [decode(context, text) for text in texts] == lists  #132 (line in Coconut source)
    assert min(_coconut.map(len, texts)) >= least  #133 (line in Coconut source)
    assert decode(hashidsSimple(b"salt"), texts[1]) == []  #134 (line in Coconut source)
    assert (  #135 (line in Coconut source)
        [decode(context, text) for text in (b"", b"!", b"a-b", texts[1] + b"a")]  #136 (line in Coconut source)
        == [[],] * 4)  #137 (line in Coconut source)



def test_hashids_errors():  #141 (line in Coconut source)
    assert decodeUsingSalt(b"", encodeUsingSalt(b"", 7)) == [7,]  #142 (line in Coconut source)
    assert None not in [  #143 (line in Coconut source)
        raised(lambda: createHashidsContext(b"", 0, "abc")),  #144 (line in Coconut source)
        raised(lambda: createHashidsContext(b"", 0, "abcdefghijklmnop ")),  #145 (line in Coconut source)
        raised(lambda: encodeUsingSalt(b"", -1)),  #146 (line in Coconut source)
        raised(lambda: encodeListUsingSalt(b"", []))]  #147 (line in Coconut source)
