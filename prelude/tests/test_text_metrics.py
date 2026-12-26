#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3a62287f

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_text_metrics.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Data.Text.Metrics, with text-metrics's own cases."""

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



from fractions import Fraction  #3 (line in Coconut source)

import pytest  #5 (line in Coconut source)

from prelude import Just  #7 (line in Coconut source)
from prelude import nothing  #7 (line in Coconut source)
from prelude.Data.Text.Metrics import damerauLevenshtein  #8 (line in Coconut source)
from prelude.Data.Text.Metrics import damerauLevenshteinNorm  #8 (line in Coconut source)
from prelude.Data.Text.Metrics import damerauLevenshteinWithin  #8 (line in Coconut source)
from prelude.Data.Text.Metrics import hamming  #8 (line in Coconut source)
from prelude.Data.Text.Metrics import indel  #8 (line in Coconut source)
from prelude.Data.Text.Metrics import indelNorm  #8 (line in Coconut source)
from prelude.Data.Text.Metrics import indelWithin  #8 (line in Coconut source)
from prelude.Data.Text.Metrics import jaccard  #8 (line in Coconut source)
from prelude.Data.Text.Metrics import jaccardGrams  #8 (line in Coconut source)
from prelude.Data.Text.Metrics import jaro  #8 (line in Coconut source)
from prelude.Data.Text.Metrics import jaroWinkler  #8 (line in Coconut source)
from prelude.Data.Text.Metrics import levenshtein  #8 (line in Coconut source)
from prelude.Data.Text.Metrics import levenshteinNorm  #8 (line in Coconut source)
from prelude.Data.Text.Metrics import levenshteinWithin  #8 (line in Coconut source)
from prelude.Data.Text.Metrics import overlap  #8 (line in Coconut source)
from prelude.Data.Text.Metrics import overlapGrams  #8 (line in Coconut source)
from prelude.Data.Text.Metrics import sorensenDice  #8 (line in Coconut source)
from prelude.Data.Text.Metrics import sorensenDiceGrams  #8 (line in Coconut source)
from prelude.Data.Text.Metrics import unrestrictedDamerauLevenshtein  #8 (line in Coconut source)
from prelude.Data.Text.Metrics import unrestrictedDamerauLevenshteinNorm  #8 (line in Coconut source)
from prelude.Data.Text.Metrics import unrestrictedDamerauLevenshteinWithin  #8 (line in Coconut source)


CASES = [  #33 (line in Coconut source)
    (levenshtein, "kitten", "sitting", 3),  #34 (line in Coconut source)
    (levenshtein, "cake", "drake", 2),  #35 (line in Coconut source)
    (levenshtein, "saturday", "sunday", 3),  #36 (line in Coconut source)
    (levenshtein, "red", "wax", 3),  #37 (line in Coconut source)
    (levenshtein, "a😀c", "abc", 1),  #38 (line in Coconut source)
    (levenshtein, "lucky", "lucky", 0),  #39 (line in Coconut source)
    (levenshtein, "", "", 0),  #40 (line in Coconut source)
    (levenshteinNorm, "kitten", "sitting", Fraction(4, 7)),  #41 (line in Coconut source)
    (levenshteinNorm, "cake", "drake", Fraction(3, 5)),  #42 (line in Coconut source)
    (levenshteinNorm, "saturday", "sunday", Fraction(5, 8)),  #43 (line in Coconut source)
    (levenshteinNorm, "red", "wax", Fraction(0, 1)),  #44 (line in Coconut source)
    (levenshteinNorm, "a😀c", "abc", Fraction(2, 3)),  #45 (line in Coconut source)
    (levenshteinNorm, "lucky", "lucky", Fraction(1, 1)),  #46 (line in Coconut source)
    (levenshteinNorm, "", "", Fraction(1, 1)),  #47 (line in Coconut source)
    (damerauLevenshtein, "veryvery long", "very long", 4),  #48 (line in Coconut source)
    (damerauLevenshtein, "thing", "think", 1),  #49 (line in Coconut source)
    (damerauLevenshtein, "nose", "ones", 2),  #50 (line in Coconut source)
    (damerauLevenshtein, "thing", "sign", 3),  #51 (line in Coconut source)
    (damerauLevenshtein, "ca", "abc", 3),  #52 (line in Coconut source)
    (damerauLevenshtein, "red", "wax", 3),  #53 (line in Coconut source)
    (damerauLevenshtein, "a😀c", "abc", 1),  #54 (line in Coconut source)
    (damerauLevenshtein, "lucky", "lucky", 0),  #55 (line in Coconut source)
    (damerauLevenshtein, "", "", 0),  #56 (line in Coconut source)
    (damerauLevenshteinNorm, "veryvery long", "very long", Fraction(9, 13)),  #57 (line in Coconut source)
    (damerauLevenshteinNorm, "thing", "think", Fraction(4, 5)),  #58 (line in Coconut source)
    (damerauLevenshteinNorm, "nose", "ones", Fraction(1, 2)),  #59 (line in Coconut source)
    (damerauLevenshteinNorm, "thing", "sign", Fraction(2, 5)),  #60 (line in Coconut source)
    (damerauLevenshteinNorm, "ca", "abc", Fraction(0, 1)),  #61 (line in Coconut source)
    (damerauLevenshteinNorm, "red", "wax", Fraction(0, 1)),  #62 (line in Coconut source)
    (damerauLevenshteinNorm, "a😀c", "abc", Fraction(2, 3)),  #63 (line in Coconut source)
    (damerauLevenshteinNorm, "lucky", "lucky", Fraction(1, 1)),  #64 (line in Coconut source)
    (damerauLevenshteinNorm, "", "", Fraction(1, 1)),  #65 (line in Coconut source)
    (unrestrictedDamerauLevenshtein, "veryvery long", "very long", 4),  #66 (line in Coconut source)
    (unrestrictedDamerauLevenshtein, "thing", "think", 1),  #67 (line in Coconut source)
    (unrestrictedDamerauLevenshtein, "nose", "ones", 2),  #68 (line in Coconut source)
    (unrestrictedDamerauLevenshtein, "thing", "sign", 3),  #69 (line in Coconut source)
    (unrestrictedDamerauLevenshtein, "ca", "abc", 2),  #70 (line in Coconut source)
    (unrestrictedDamerauLevenshtein, "red", "wax", 3),  #71 (line in Coconut source)
    (unrestrictedDamerauLevenshtein, "a😀c", "abc", 1),  #72 (line in Coconut source)
    (unrestrictedDamerauLevenshtein, "lucky", "lucky", 0),  #73 (line in Coconut source)
    (unrestrictedDamerauLevenshtein, "", "", 0),  #74 (line in Coconut source)
    (unrestrictedDamerauLevenshteinNorm, "ca", "abc", Fraction(1, 3)),  #75 (line in Coconut source)
    (unrestrictedDamerauLevenshteinNorm, "nose", "ones", Fraction(1, 2)),  #76 (line in Coconut source)
    (unrestrictedDamerauLevenshteinNorm, "red", "wax", Fraction(0, 1)),  #77 (line in Coconut source)
    (unrestrictedDamerauLevenshteinNorm, "lucky", "lucky", Fraction(1, 1)),  #78 (line in Coconut source)
    (unrestrictedDamerauLevenshteinNorm, "", "", Fraction(1, 1)),  #79 (line in Coconut source)
    (indel, "kitten", "sitting", 5),  #80 (line in Coconut source)
    (indel, "night", "nacht", 4),  #81 (line in Coconut source)
    (indel, "red", "wax", 6),  #82 (line in Coconut source)
    (indel, "a😀c", "abc", 2),  #83 (line in Coconut source)
    (indel, "lucky", "lucky", 0),  #84 (line in Coconut source)
    (indel, "", "lucky", 5),  #85 (line in Coconut source)
    (indel, "", "", 0),  #86 (line in Coconut source)
    (indelNorm, "kitten", "sitting", Fraction(8, 13)),  #87 (line in Coconut source)
    (indelNorm, "night", "nacht", Fraction(3, 5)),  #88 (line in Coconut source)
    (indelNorm, "red", "wax", Fraction(0, 1)),  #89 (line in Coconut source)
    (indelNorm, "a😀c", "abc", Fraction(2, 3)),  #90 (line in Coconut source)
    (indelNorm, "lucky", "lucky", Fraction(1, 1)),  #91 (line in Coconut source)
    (indelNorm, "", "lucky", Fraction(0, 1)),  #92 (line in Coconut source)
    (indelNorm, "", "", Fraction(1, 1)),  #93 (line in Coconut source)
    (_coconut_partial(levenshteinWithin, 3), "kitten", "sitting", Just(3)),  #94 (line in Coconut source)
    (_coconut_partial(levenshteinWithin, 2), "kitten", "sitting", nothing),  #95 (line in Coconut source)
    (_coconut_partial(levenshteinWithin, 0), "", "", Just(0)),  #96 (line in Coconut source)
    (_coconut_partial(damerauLevenshteinWithin, 1), "thing", "think", Just(1)),  #97 (line in Coconut source)
    (_coconut_partial(damerauLevenshteinWithin, 2), "ca", "abc", nothing),  #98 (line in Coconut source)
    (_coconut_partial(damerauLevenshteinWithin, 0), "", "", Just(0)),  #99 (line in Coconut source)
    (_coconut_partial(unrestrictedDamerauLevenshteinWithin, 2), "ca", "abc", Just(2)),  #100 (line in Coconut source)
    (_coconut_partial(unrestrictedDamerauLevenshteinWithin, 1), "ca", "abc", nothing),  #101 (line in Coconut source)
    (_coconut_partial(unrestrictedDamerauLevenshteinWithin, 0), "", "", Just(0)),  #102 (line in Coconut source)
    (_coconut_partial(indelWithin, 5), "kitten", "sitting", Just(5)),  #103 (line in Coconut source)
    (_coconut_partial(indelWithin, 4), "kitten", "sitting", nothing),  #104 (line in Coconut source)
    (_coconut_partial(indelWithin, 0), "", "", Just(0)),  #105 (line in Coconut source)
    (_coconut_partial(overlapGrams, 2), "night", "nacht", Fraction(1, 2)),  #106 (line in Coconut source)
    (_coconut_partial(overlapGrams, 2), "listen", "silent", Fraction(1, 7)),  #107 (line in Coconut source)
    (_coconut_partial(overlapGrams, 2), "a", "b", Fraction(0, 1)),  #108 (line in Coconut source)
    (_coconut_partial(overlapGrams, 2), "", "lucky", Fraction(1, 1)),  #109 (line in Coconut source)
    (_coconut_partial(overlapGrams, 2), "", "", Fraction(1, 1)),  #110 (line in Coconut source)
    (_coconut_partial(overlapGrams, 3), "a😀c", "a😀c", Fraction(1, 1)),  #111 (line in Coconut source)
    (_coconut_partial(jaccardGrams, 2), "night", "nacht", Fraction(1, 3)),  #112 (line in Coconut source)
    (_coconut_partial(jaccardGrams, 2), "listen", "silent", Fraction(1, 13)),  #113 (line in Coconut source)
    (_coconut_partial(jaccardGrams, 2), "a", "b", Fraction(0, 1)),  #114 (line in Coconut source)
    (_coconut_partial(jaccardGrams, 2), "", "lucky", Fraction(0, 1)),  #115 (line in Coconut source)
    (_coconut_partial(jaccardGrams, 2), "", "", Fraction(1, 1)),  #116 (line in Coconut source)
    (_coconut_partial(jaccardGrams, 3), "a😀c", "a😀c", Fraction(1, 1)),  #117 (line in Coconut source)
    (_coconut_partial(sorensenDiceGrams, 2), "night", "nacht", Fraction(1, 2)),  #118 (line in Coconut source)
    (_coconut_partial(sorensenDiceGrams, 2), "listen", "silent", Fraction(1, 7)),  #119 (line in Coconut source)
    (_coconut_partial(sorensenDiceGrams, 2), "a", "b", Fraction(0, 1)),  #120 (line in Coconut source)
    (_coconut_partial(sorensenDiceGrams, 2), "", "lucky", Fraction(0, 1)),  #121 (line in Coconut source)
    (_coconut_partial(sorensenDiceGrams, 2), "", "", Fraction(1, 1)),  #122 (line in Coconut source)
    (_coconut_partial(sorensenDiceGrams, 3), "a😀c", "a😀c", Fraction(1, 1)),  #123 (line in Coconut source)
    (hamming, "karolin", "kathrin", Just(3)),  #124 (line in Coconut source)
    (hamming, "karolin", "kerstin", Just(3)),  #125 (line in Coconut source)
    (hamming, "1011101", "1001001", Just(2)),  #126 (line in Coconut source)
    (hamming, "2173896", "2233796", Just(3)),  #127 (line in Coconut source)
    (hamming, "toned", "roses", Just(3)),  #128 (line in Coconut source)
    (hamming, "red", "wax", Just(3)),  #129 (line in Coconut source)
    (hamming, "a😀c", "abc", Just(1)),  #130 (line in Coconut source)
    (hamming, "lucky", "lucky", Just(0)),  #131 (line in Coconut source)
    (hamming, "", "", Just(0)),  #132 (line in Coconut source)
    (hamming, "small", "big", nothing),  #133 (line in Coconut source)
    (jaro, "aa", "a", Fraction(5, 6)),  #134 (line in Coconut source)
    (jaro, "a", "aa", Fraction(5, 6)),  #135 (line in Coconut source)
    (jaro, "martha", "marhta", Fraction(17, 18)),  #136 (line in Coconut source)
    (jaro, "marhta", "martha", Fraction(17, 18)),  #137 (line in Coconut source)
    (jaro, "dwayne", "duane", Fraction(37, 45)),  #138 (line in Coconut source)
    (jaro, "duane", "dwayne", Fraction(37, 45)),  #139 (line in Coconut source)
    (jaro, "dixon", "dicksonx", Fraction(23, 30)),  #140 (line in Coconut source)
    (jaro, "dicksonx", "dixon", Fraction(23, 30)),  #141 (line in Coconut source)
    (jaro, "jones", "johnson", Fraction(83, 105)),  #142 (line in Coconut source)
    (jaro, "johnson", "jones", Fraction(83, 105)),  #143 (line in Coconut source)
    (jaro, "brain", "brian", Fraction(14, 15)),  #144 (line in Coconut source)
    (jaro, "brian", "brain", Fraction(14, 15)),  #145 (line in Coconut source)
    (jaro, "five", "ten", Fraction(0, 1)),  #146 (line in Coconut source)
    (jaro, "ten", "five", Fraction(0, 1)),  #147 (line in Coconut source)
    (jaro, "lucky", "lucky", Fraction(1, 1)),  #148 (line in Coconut source)
    (jaro, "a😀c", "abc", Fraction(7, 9)),  #149 (line in Coconut source)
    (jaro, "b", "abcd", Fraction(3, 4)),  #150 (line in Coconut source)
    (jaro, "caa", "aacaaa", Fraction(13, 18)),  #151 (line in Coconut source)
    (jaro, "xyzpqr", "yzxpqr", Fraction(17, 18)),  #152 (line in Coconut source)
    (jaro, "", "", Fraction(1, 1)),  #153 (line in Coconut source)
    (jaro, "", "a", Fraction(0, 1)),  #154 (line in Coconut source)
    (jaroWinkler, "aa", "a", Fraction(17, 20)),  #155 (line in Coconut source)
    (jaroWinkler, "a", "aa", Fraction(17, 20)),  #156 (line in Coconut source)
    (jaroWinkler, "martha", "marhta", Fraction(173, 180)),  #157 (line in Coconut source)
    (jaroWinkler, "marhta", "martha", Fraction(173, 180)),  #158 (line in Coconut source)
    (jaroWinkler, "dwayne", "duane", Fraction(21, 25)),  #159 (line in Coconut source)
    (jaroWinkler, "duane", "dwayne", Fraction(21, 25)),  #160 (line in Coconut source)
    (jaroWinkler, "dixon", "dicksonx", Fraction(61, 75)),  #161 (line in Coconut source)
    (jaroWinkler, "dicksonx", "dixon", Fraction(61, 75)),  #162 (line in Coconut source)
    (jaroWinkler, "jones", "johnson", Fraction(437, 525)),  #163 (line in Coconut source)
    (jaroWinkler, "johnson", "jones", Fraction(437, 525)),  #164 (line in Coconut source)
    (jaroWinkler, "brain", "brian", Fraction(71, 75)),  #165 (line in Coconut source)
    (jaroWinkler, "brian", "brain", Fraction(71, 75)),  #166 (line in Coconut source)
    (jaroWinkler, "five", "ten", Fraction(0, 1)),  #167 (line in Coconut source)
    (jaroWinkler, "ten", "five", Fraction(0, 1)),  #168 (line in Coconut source)
    (jaroWinkler, "lucky", "lucky", Fraction(1, 1)),  #169 (line in Coconut source)
    (jaroWinkler, "a😀c", "abc", Fraction(4, 5)),  #170 (line in Coconut source)
    (jaroWinkler, "b", "abcd", Fraction(3, 4)),  #171 (line in Coconut source)
    (jaroWinkler, "caa", "aacaaa", Fraction(13, 18)),  #172 (line in Coconut source)
    (jaroWinkler, "xyzpqr", "yzxpqr", Fraction(17, 18)),  #173 (line in Coconut source)
    (jaroWinkler, "", "", Fraction(1, 1)),  #174 (line in Coconut source)
    (jaroWinkler, "", "a", Fraction(0, 1)),  #175 (line in Coconut source)
    (jaroWinkler, "aaaaaaaaaab", "aaaaaaaaaa", Fraction(54, 55)),  #176 (line in Coconut source)
    (overlap, "fly", "butterfly", Fraction(1, 1)),  #177 (line in Coconut source)
    (overlap, "night", "nacht", Fraction(3, 5)),  #178 (line in Coconut source)
    (overlap, "context", "contact", Fraction(5, 7)),  #179 (line in Coconut source)
    (overlap, "red", "wax", Fraction(0, 1)),  #180 (line in Coconut source)
    (overlap, "a😀c", "abc", Fraction(2, 3)),  #181 (line in Coconut source)
    (overlap, "lucky", "lucky", Fraction(1, 1)),  #182 (line in Coconut source)
    (overlap, "", "lucky", Fraction(1, 1)),  #183 (line in Coconut source)
    (overlap, "", "", Fraction(1, 1)),  #184 (line in Coconut source)
    (jaccard, "xxx", "xyx", Fraction(1, 2)),  #185 (line in Coconut source)
    (jaccard, "night", "nacht", Fraction(3, 7)),  #186 (line in Coconut source)
    (jaccard, "context", "contact", Fraction(5, 9)),  #187 (line in Coconut source)
    (jaccard, "a😀c", "abc", Fraction(1, 2)),  #188 (line in Coconut source)
    (jaccard, "lucky", "lucky", Fraction(1, 1)),  #189 (line in Coconut source)
    (jaccard, "", "lucky", Fraction(0, 1)),  #190 (line in Coconut source)
    (jaccard, "", "", Fraction(1, 1)),  #191 (line in Coconut source)
    (sorensenDice, "xxx", "xyx", Fraction(2, 3)),  #192 (line in Coconut source)
    (sorensenDice, "night", "nacht", Fraction(3, 5)),  #193 (line in Coconut source)
    (sorensenDice, "context", "contact", Fraction(5, 7)),  #194 (line in Coconut source)
    (sorensenDice, "a😀c", "abc", Fraction(2, 3)),  #195 (line in Coconut source)
    (sorensenDice, "lucky", "lucky", Fraction(1, 1)),  #196 (line in Coconut source)
    (sorensenDice, "", "lucky", Fraction(0, 1)),  #197 (line in Coconut source)
    (sorensenDice, "", "", Fraction(1, 1))]  #198 (line in Coconut source)


@pytest.mark.parametrize("metric,a,b,expected", CASES)  #202 (line in Coconut source)
def test_cases(metric, a, b, expected) -> None:  #203 (line in Coconut source)
    assert metric(a, b) == expected  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cases)  #202 (line in Coconut source)


WORDS = [  #207 (line in Coconut source)
    "",  #208 (line in Coconut source)
    "a",  #209 (line in Coconut source)
    "ab",  #210 (line in Coconut source)
    "ba",  #211 (line in Coconut source)
    "abcd",  #212 (line in Coconut source)
    "badc",  #213 (line in Coconut source)
    "kitten",  #214 (line in Coconut source)
    "sitting",  #215 (line in Coconut source)
    "saturday",  #216 (line in Coconut source)
    "sunday",  #217 (line in Coconut source)
    "mississippi",  #218 (line in Coconut source)
    "imsspipissi"]  #219 (line in Coconut source)


@pytest.mark.parametrize(  #223 (line in Coconut source)
    "metric,within", [  #224 (line in Coconut source)
        (levenshtein, levenshteinWithin),  #226 (line in Coconut source)
        (damerauLevenshtein, damerauLevenshteinWithin),  #227 (line in Coconut source)
        (unrestrictedDamerauLevenshtein, unrestrictedDamerauLevenshteinWithin),  #228 (line in Coconut source)
        (indel, indelWithin)])  #229 (line in Coconut source)
def test_limits(metric, within) -> None:  #232 (line in Coconut source)
    pairs = [(a, b) for a in WORDS for b in WORDS]  #233 (line in Coconut source)
    assert [metric(a, b) for a, b in pairs] == [metric(b, a) for a, b in pairs]  #234 (line in Coconut source)
    assert all(  #235 (line in Coconut source)
        (within(k, a, b) == (Just(metric(a, b)) if metric(a, b) <= k else nothing)  #236 (line in Coconut source)
        for a, b in pairs  #237 (line in Coconut source)
        for k in range(-1, 12)))  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_limits)  #223 (line in Coconut source)


def test_order_of_distances() -> None:  #242 (line in Coconut source)
    # each kind of edit that's allowed can only make the distance shorter
    distances = [[  #244 (line in Coconut source)
            f(a, b)  #246 (line in Coconut source)
            for f in (  #247 (line in Coconut source)
                unrestrictedDamerauLevenshtein, damerauLevenshtein, levenshtein, indel)]  #248 (line in Coconut source)
        for a in WORDS  #251 (line in Coconut source)
        for b in WORDS]  #252 (line in Coconut source)
    assert all((list(ds) == sorted(ds) for ds in distances))  #254 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_order_of_distances)  #242 (line in Coconut source)
