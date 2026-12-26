#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6821a212

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_formatting.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests of Formatting, most of which are the formatting package's own.
"""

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



from datetime import date  #5 (line in Coconut source)
from datetime import datetime  #5 (line in Coconut source)
from datetime import timedelta  #5 (line in Coconut source)
from datetime import timezone  #5 (line in Coconut source)

import pytest  #7 (line in Coconut source)

from prelude import Just  #9 (line in Coconut source)
from prelude import Left  #9 (line in Coconut source)
from prelude import Right  #9 (line in Coconut source)
from prelude import fst  #9 (line in Coconut source)
from prelude import mempty  #9 (line in Coconut source)
from prelude import nothing  #9 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #9 (line in Coconut source)
from prelude.Control.Lens import _1  #10 (line in Coconut source)
from prelude.Data.Char import isSpace  #11 (line in Coconut source)
from prelude.Data.Char import isUpper  #11 (line in Coconut source)
from prelude.Data.Scientific import Exponent  #12 (line in Coconut source)
from prelude.Data.Scientific import Fixed  #12 (line in Coconut source)
from prelude.Data.Scientific import Generic  #12 (line in Coconut source)
from prelude.Data.Scientific import scientific  #12 (line in Coconut source)
from prelude.Data.Time.LocalTime import TimeOfDay  #13 (line in Coconut source)
from prelude.Formatting import _coconut_op_U25_U2b  #14 (line in Coconut source)
from prelude.Formatting import _coconut_op_U3c_U25_U2b_U3e  #14 (line in Coconut source)
from prelude.Formatting import _coconut_op_U25_U2e  #14 (line in Coconut source)
from prelude.Formatting.Clock import timeSpecs  #15 (line in Coconut source)
from prelude.System.Clock import TimeSpec  #16 (line in Coconut source)
from prelude.base.io import unsafePerformIO  #17 (line in Coconut source)
from prelude.tests.helpers import raised  #18 (line in Coconut source)
import prelude.Data.Text as Text  #19 (line in Coconut source)
import prelude.Formatting as F  #20 (line in Coconut source)
import prelude.Formatting.ShortFormatters as Short  #21 (line in Coconut source)
import prelude.Formatting.Time as Time  #22 (line in Coconut source)


_shown = [  #25 (line in Coconut source)
    ((_coconut_op_U3c_U3e)(F.later(ident), F.later(ident)), "x", "xx"),  #26 (line in Coconut source)
    (F.int, 10**16 - 1, "9999999999999999"),  #27 (line in Coconut source)
    (F.groupInt(3, ","), -100, "-100"),  #28 (line in Coconut source)
    (F.groupInt(3, ","), -100000000, "-100,000,000"),  #29 (line in Coconut source)
    (F.groupInt(3, ","), 100000000, "100,000,000"),  #30 (line in Coconut source)
    (F.groupInt(0, ","), 100000000, "100000000"),  #31 (line in Coconut source)
    (F.commas, 1234567, "1,234,567"),  #32 (line in Coconut source)
    (F.left(3, "0"), 0, "000"),  #33 (line in Coconut source)
    (F.right(3, "."), 7, "7.."),  #34 (line in Coconut source)
    (F.center(5, " "), "abc", " abc "),  #35 (line in Coconut source)
    (F.fitLeft(3), "hello", "hel"),  #36 (line in Coconut source)
    (F.fitRight(3), "hello", "llo"),  #37 (line in Coconut source)
    (F.shortest, 0.01, "0.01"),  #38 (line in Coconut source)
    (F.fixed(4), 12.123456, "12.1235"),  #39 (line in Coconut source)
    (F.float, 12.123456, "12.123456"),  #40 (line in Coconut source)
    (F.shortest, 12.0, "12"),  #41 (line in Coconut source)
    (F.shortest, 1e21, "1" + "0" * 21),  #42 (line in Coconut source)
    (F.sci, scientific(60221409, 16), "6.0221409e23"),  #43 (line in Coconut source)
    (F.scifmt(Exponent(), Just(3)), scientific(60221409, 16), "6.022e23"),  #44 (line in Coconut source)
    (F.scifmt(Exponent(), nothing), scientific(60221409, 16), "6.0221409e23"),  #45 (line in Coconut source)
    (F.scifmt(Fixed(), nothing), scientific(60221409, 16), "602214090000000000000000.0"),  #46 (line in Coconut source)
    (F.scifmt(Generic(), Just(5)), scientific(60221409, 16), "6.02214e23"),  #47 (line in Coconut source)
    (F.bytes(F.shortest), 1024, "1KB"),  #48 (line in Coconut source)
    (F.bytes(F.shortest), 0, "0B"),  #49 (line in Coconut source)
    (F.bytes(F.shortest), -1536, "-1.5KB"),  #50 (line in Coconut source)
    (F.bytes(F.fixed(2)), 1234567890, "1.15GB"),  #51 (line in Coconut source)
    (F.build, "", ""),  #52 (line in Coconut source)
    (F.build, "hi", "hi"),  #53 (line in Coconut source)
    (F.build, [1, 2, 3], "[1,2,3]"),  #54 (line in Coconut source)
    (F.build, [], "[]"),  #55 (line in Coconut source)
    (F.build, Just(1.5), "1.5"),  #56 (line in Coconut source)
    (F.build, nothing, ""),  #57 (line in Coconut source)
    (F.build, date(2024, 2, 9), "2024-02-09"),  #58 (line in Coconut source)
    (F.build, True, "True"),  #59 (line in Coconut source)
    (F.shown, "hi", '"hi"'),  #60 (line in Coconut source)
    (F.asInt, True, "1"),  #61 (line in Coconut source)
    (F.base(36), 1295, "zz"),  #62 (line in Coconut source)
    (F.bin, -5, "-101"),  #63 (line in Coconut source)
    (F.oct, 8, "10"),  #64 (line in Coconut source)
    (F.hex, 255, "ff"),  #65 (line in Coconut source)
    (F.prefixHex, 255, "0xff"),  #66 (line in Coconut source)
    (F.prefixOct, 8, "0o10"),  #67 (line in Coconut source)
    (F.prefixBin, 0, "0b0"),  #68 (line in Coconut source)
    (F.maybed("Goodbye", F.text), nothing, "Goodbye"),  #69 (line in Coconut source)
    (F.maybed("Goodbye", F.text), Just("Hello"), "Hello"),  #70 (line in Coconut source)
    (F.optioned(F.text), nothing, ""),  #71 (line in Coconut source)
    (F.optioned(F.text), Just("Hello"), "Hello"),  #72 (line in Coconut source)
    (F.eithered(F.text, F.int), Left("Error!"), "Error!"),  #73 (line in Coconut source)
    (F.eithered(F.text, F.int), Right(69), "69"),  #74 (line in Coconut source)
    (F.lefted(F.text), Left("bingo"), "bingo"),  #75 (line in Coconut source)
    (F.lefted(F.text), Right(16), ""),  #76 (line in Coconut source)
    (F.righted(F.text), Left(16), ""),  #77 (line in Coconut source)
    (F.righted(F.text), Right("bingo"), "bingo"),  #78 (line in Coconut source)
    (F.concatenated(F.text), ["one", "two", "three"], "onetwothree"),  #79 (line in Coconut source)
    (F.joinedWith(lambda xs: "".join(reversed(xs)), F.int), [123, 456, 789], "789456123"),  #80 (line in Coconut source)
    (F.intercalated("||", F.int), [1, 2, 3], "1||2||3"),  #81 (line in Coconut source)
    (F.unworded(F.int), [1, 2, 3], "1 2 3"),  #82 (line in Coconut source)
    (F.unlined(F.char), "abc", "a\nb\nc\n"),  #83 (line in Coconut source)
    (F.spaced(F.int), [1, 2, 3], "1 2 3"),  #84 (line in Coconut source)
    (F.took(5, F.commaSep(F.int)), count(1), "1,2,3,4,5"),  #85 (line in Coconut source)
    (F.took(3, F.commaSpaceSep(F.ords)), count(1), "1st, 2nd, 3rd"),  #86 (line in Coconut source)
    (F.list(F.stext), ["one", "two", "three"], "[one, two, three]"),  #87 (line in Coconut source)
    (F.list(F.text), Just("one"), "[one]"),  #88 (line in Coconut source)
    (F.qlist(F.stext), ["one", "two", "three"], '["one", "two", "three"]'),  #89 (line in Coconut source)
    (F.took(7, F.list(F.bin)), count(1), "[1, 10, 11, 100, 101, 110, 111]"),  #90 (line in Coconut source)
    (F.dropped(3, F.list(F.int)), range(1, 7), "[4, 5, 6]"), (  #91 (line in Coconut source)
        F.splat(isSpace, F.commaSpaceSep, F.stext),  #93 (line in Coconut source)
        "This\t  is\n\t\t  poorly formatted   ",  #94 (line in Coconut source)
        "This, , , is, , , , , poorly, formatted, , , "),  #95 (line in Coconut source)
    (F.splatWith(_coconut_partial(Text.chunksOf, 3), F.list, F.int), 1234567890, "[123, 456, 789, 0]"),  #97 (line in Coconut source)
    (F.splatOn(",", F.unlined, F.text), "one,two,three", "one\ntwo\nthree\n"),  #98 (line in Coconut source)
    (F.worded(F.list, F.text), "one  two three  ", "[one, two, three]"), (  #99 (line in Coconut source)
        F.lined(F.qlist, F.text),  #101 (line in Coconut source)
        "one two three\n\nfour five six\nseven eight nine\n\n",  #102 (line in Coconut source)
        '["one two three", "", "four five six", "seven eight nine", ""]'),  #103 (line in Coconut source)
    (F.alteredWith(_coconut.operator.itemgetter((_coconut.slice(None, None, -1))), F.int), 123456, "654321"),  #105 (line in Coconut source)
    (F.charsKeptIf(isUpper, F.text), "Data.Char.isUpper", "DCU"),  #106 (line in Coconut source)
    (F.charsRemovedIf(isUpper, F.text), "Data.Char.isUpper", "ata.har.ispper"), (  #107 (line in Coconut source)
        F.replaced("Bruce", "<redacted>", F.stext),  #109 (line in Coconut source)
        "Bruce replied that Bruce's name was, in fact, '<redacted>'.",  #110 (line in Coconut source)
        "<redacted> replied that <redacted>'s name was, in fact, '<redacted>'."), (  #111 (line in Coconut source)
        F.uppercased(F.text),  #114 (line in Coconut source)
        "I'm not shouting, you're shouting.",  #115 (line in Coconut source)
        "I'M NOT SHOUTING, YOU'RE SHOUTING."),  #116 (line in Coconut source)
    (F.lowercased(F.text), "Cd SrC/; Rm -Rf *", "cd src/; rm -rf *"),  #118 (line in Coconut source)
    (F.titlecased(F.string), "the life of brian", "The Life Of Brian"),  #119 (line in Coconut source)
    (F.ltruncated(5, F.text), "hellos", "he..."),  #120 (line in Coconut source)
    (F.ltruncated(5, F.text), "hello", "hello"),  #121 (line in Coconut source)
    (F.rtruncated(5, F.text), "hellos", "...os"),  #122 (line in Coconut source)
    (F.rtruncated(5, F.text), "hello", "hello"), (  #123 (line in Coconut source)
        F.ctruncated(15, 4, F.text),  #125 (line in Coconut source)
        "The quick brown fox jumps over the lazy dog.",  #126 (line in Coconut source)
        "The quick brown...dog."),  #127 (line in Coconut source)
    (F.ctruncated(15, 4, F.text), "The quick brown fox", "The quick brown fox"),  #129 (line in Coconut source)
    (F.lpadded(7, " ", F.int), 1, "      1"),  #130 (line in Coconut source)
    (F.lpadded(7, " ", F.int), 123456789, "123456789"),  #131 (line in Coconut source)
    (F.rpadded(7, " ", F.int), 1, "1      "),  #132 (line in Coconut source)
    (F.cpadded(7, " ", F.int), 1, "   1   "),  #133 (line in Coconut source)
    (F.lfixed(10, " ", F.int), 123, "123       "),  #134 (line in Coconut source)
    (F.lfixed(10, " ", F.int), 1234567890, "1234567890"),  #135 (line in Coconut source)
    (F.lfixed(10, " ", F.int), 123456789012345, "1234567..."),  #136 (line in Coconut source)
    (F.rfixed(10, " ", F.int), 123, "       123"),  #137 (line in Coconut source)
    (F.rfixed(10, " ", F.int), 1234567890, "1234567890"),  #138 (line in Coconut source)
    (F.rfixed(10, " ", F.int), 123456789012345, "...9012345"),  #139 (line in Coconut source)
    (F.cfixed(4, 3, " ", F.int), 123, "    123   "),  #140 (line in Coconut source)
    (F.cfixed(4, 3, " ", F.int), 1234567890, "1234567890"),  #141 (line in Coconut source)
    (F.cfixed(4, 3, " ", F.int), 123456789012345, "1234...345"), (  #142 (line in Coconut source)
        "The answer is: " + F.prefixed("wait for it... ", F.int),  #144 (line in Coconut source)
        42,  #145 (line in Coconut source)
        "The answer is: wait for it... 42"), (  #146 (line in Coconut source)
        F.unlined(F.indented(4, F.prefixed("- ", F.int))),  #149 (line in Coconut source)
        [1, 2, 3],  #150 (line in Coconut source)
        "    - 1\n    - 2\n    - 3\n"),  #151 (line in Coconut source)
    (F.suffixed("!!!", F.int), 7, "7!!!"),  #153 (line in Coconut source)
    (F.surrounded("***", F.string), "glue", "***glue***"),  #154 (line in Coconut source)
    (F.enclosed("<!--", "-->", F.text), "an html comment", "<!--an html comment-->"), (  #155 (line in Coconut source)
        "The object is: " + F.squoted(F.shown) % ".",  #157 (line in Coconut source)
        Just(nothing),  #158 (line in Coconut source)
        "The object is: 'Just Nothing'."), (  #159 (line in Coconut source)
        "He said it was based on " + F.dquoted(F.stext) % ".",  #162 (line in Coconut source)
        "science",  #163 (line in Coconut source)
        'He said it was based on "science".'),  #164 (line in Coconut source)
    (F.took(5, F.list(F.parenthesised(F.int))), count(1), "[(1), (2), (3), (4), (5)]"),  #166 (line in Coconut source)
    (F.squared(F.int), 7, "[7]"),  #167 (line in Coconut source)
    ("\\begin" + F.braced(F.text), "section", "\\begin{section}"),  #168 (line in Coconut source)
    (F.list(F.angled(F.text)), ["html", "head"], "[<html>, <head>]"),  #169 (line in Coconut source)
    ((_coconut_op_U25_U2b)((_coconut_op_U25_U2b)(  #170 (line in Coconut source)
        "Be sure to run", F.backticked(F.builder)), "as root."),  #171 (line in Coconut source)
        ":(){:|:&};:",  #172 (line in Coconut source)
        "Be sure to run `:(){:|:&};:` as root."),  #173 (line in Coconut source)
    (F.indented(4, F.int), 7, "    7"), (  #175 (line in Coconut source)
        "The lucky numbers are:\n" + F.indentedLines(4, F.int),  #177 (line in Coconut source)
        [7, 13, 1, 42],  #178 (line in Coconut source)
        "The lucky numbers are:\n    7\n    13\n    1\n    42\n"),  #179 (line in Coconut source)
    (F.reindented(2, F.text), "one\ntwo\nthree", "  one\n  two\n  three\n"),  #181 (line in Coconut source)
    (F.list(F.roundedTo(F.int)), [10.66, 6.66, 1.0, 3.4], "[11, 7, 1, 3]"),  #182 (line in Coconut source)
    (F.list(F.truncatedTo(F.int)), [10.66, 6.66, 1.0, 3.4], "[10, 6, 1, 3]"),  #183 (line in Coconut source)
    (F.list(F.ceilingedTo(F.int)), [10.66, 6.66, 1.0, 3.4], "[11, 7, 1, 4]"),  #184 (line in Coconut source)
    (F.list(F.flooredTo(F.int)), [10.66, 6.66, 1.0, 3.4], "[10, 6, 1, 3]"),  #185 (line in Coconut source)
    (F.accessed(fst, F.int), (1, "hello"), "1"),  #186 (line in Coconut source)
    (F.viewed(_1, F.int), (1, "hello"), "1"),  #187 (line in Coconut source)
    (F.binPrefix(16), 4097, "0b0001000000000001"),  #188 (line in Coconut source)
    (F.octPrefix(16), 4097, "0o0000000000010001"),  #189 (line in Coconut source)
    (F.hexPrefix(16), 4097, "0x0000000000001001"),  #190 (line in Coconut source)
    ((_coconut_op_U3c_U25_U2b_U3e)((_coconut_op_U3c_U25_U2b_U3e)(Time.year, Time.month), Time.dayOfMonth), date(2022, 6, 6), "2022 06 06"),  #191 (line in Coconut source)
    ((_coconut_op_U25_U2e)(F.uppercased(F.text), F.shown), Just(True), "JUST TRUE"),  #192 (line in Coconut source)
    ((_coconut_op_U25_U2e)(Short.l(4, "0"), Short.x), 171, "00ab"),  #193 (line in Coconut source)
    (Short.f(1), 2, "2.0")]  #194 (line in Coconut source)


@pytest.mark.parametrize("fmt, x, expected", _shown)  #198 (line in Coconut source)
def test_formatters(fmt, x, expected):  #199 (line in Coconut source)
    assert F.format(fmt, x) == expected  #200 (line in Coconut source)



def test_ords():  #203 (line in Coconut source)
    assert [F.format(F.ords, n) for n in (1, 2, 3, 4, 10, 11, 12, 13, 14, 20, 21, 22, 23, 24, 101, 111, 112)] == (  #204 (line in Coconut source)
        "1st 2nd 3rd 4th 10th 11th 12th 13th 14th 20th 21st 22nd 23rd 24th 101st 111th 112th".split())  #205 (line in Coconut source)



def test_plural():  #209 (line in Coconut source)
    assert (  #210 (line in Coconut source)
        F.format(F.int % " " + F.plural("person", "people") % ".", 1, 1) == "1 person.")  #211 (line in Coconut source)
    same = (_coconut_op_U3c_U3e)(F.int % " ", F.plural("person", "people") % ".")  #213 (line in Coconut source)
    assert [F.format(same, n) for n in (1, 3)] == ["1 person.", "3 people."]  #214 (line in Coconut source)



def test_put_together():  #217 (line in Coconut source)
    greeting = "Hello, " + F.text + "! You have " + F.int + " new messages."  #218 (line in Coconut source)
    assert F.format(greeting, "Ann", 3) == "Hello, Ann! You have 3 new messages."  #219 (line in Coconut source)
    assert (  #220 (line in Coconut source)
        F.format(F.text % ", " % F.text, "a", "b")  #221 (line in Coconut source)
        == F.format((_coconut_op_U25_U2b)(F.text, F.text), "a,", "b")  #222 (line in Coconut source)
        == "a, b")  #223 (line in Coconut source)
    assert F.format("just text") == F.format(F.now("just text")) == "just text"  #225 (line in Coconut source)
    assert (_coconut_partial(F.format, greeting, "Bo"))(1) == "Hello, Bo! You have 1 new messages."  #226 (line in Coconut source)
    assert (  #227 (line in Coconut source)
        F.format(F.uppercased(greeting), "Ann", 3)  #228 (line in Coconut source)
        == "HELLO, ANN! YOU HAVE 3 NEW MESSAGES.")  #229 (line in Coconut source)
    assert F.format((_coconut_op_U3c_U3e)(mempty, F.int), 3) == "3"  #231 (line in Coconut source)
    assert "given 1 of the format's 2 arguments" in str(  #232 (line in Coconut source)
        raised(_coconut_implicit_lambda(lambda _=None: F.format(greeting, "Ann"))))  #233 (line in Coconut source)
    assert repr(greeting) == "<Format of 2 arguments>"  #235 (line in Coconut source)
    assert F.formatted(len, greeting, "Ann", 3) == 36  #236 (line in Coconut source)



def test_printing(capsys):  #239 (line in Coconut source)
    unsafePerformIO(F.fprint(F.int % "\n", 3))  #240 (line in Coconut source)
    unsafePerformIO(F.fprintLn("a" + F.int, 3))  #241 (line in Coconut source)
    assert capsys.readouterr().out == "3\na3\n"  #242 (line in Coconut source)



def test_times():  #245 (line in Coconut source)
    t = datetime(2024, 2, 9, 14, 5, 3, 250000, tzinfo=timezone.utc)  #246 (line in Coconut source)
    assert (  #247 (line in Coconut source)
        F.format("It's " + Time.hm + " on " + Time.dayName, t, t)  #248 (line in Coconut source)
        == "It's 14:05 on Friday")  #249 (line in Coconut source)
    assert (  #251 (line in Coconut source)
        F.format((_coconut_op_U25_U2b)((_coconut_op_U25_U2b)(Time.dayOfMonthOrd, Time.monthName), Time.year), t, t, t)  #252 (line in Coconut source)
        == "9th February 2024")  #253 (line in Coconut source)
    assert F.format(Time.hms, TimeOfDay(9, 8, 7)) == "09:08:07"  #255 (line in Coconut source)
    assert F.format(Time.hour12S % Time.dayHalf, t, t) == " 2pm"  #256 (line in Coconut source)
    assert F.format(Time.customTimeFmt("%Y-W%V"), t) == "2024-W06"  #257 (line in Coconut source)



@pytest.mark.parametrize("seconds, plain, fixed", [  #260 (line in Coconut source)
    (0.5, "500 milliseconds", "in 500 milliseconds"),  #261 (line in Coconut source)
    (3, "3 seconds", "in 3 seconds"),  #262 (line in Coconut source)
    (-60, "a minute", "a minute ago"),  #263 (line in Coconut source)
    (180, "3 minutes", "in 3 minutes"),  #264 (line in Coconut source)
    (-1800, "half an hour", "half an hour ago"),  #265 (line in Coconut source)
    (3600, "an hour", "in an hour"),  #266 (line in Coconut source)
    (3600 * 3, "a few hours", "in a few hours"),  #267 (line in Coconut source)
    (3600 * 5, "5 hours", "in 5 hours"),  #268 (line in Coconut source)
    (86400 * 8, "a week", "in a week"),  #269 (line in Coconut source)
    (-86400 * 365 * 3, "3 years", "3 years ago")])  #270 (line in Coconut source)
def test_diff(seconds, plain, fixed):  #272 (line in Coconut source)
    assert (F.format(Time.diff(False), seconds), F.format(Time.diff(True), seconds)) == (  #273 (line in Coconut source)
        plain, fixed)  #274 (line in Coconut source)



def test_diff_of_timedelta():  #278 (line in Coconut source)
    assert F.format(Time.diff(True), timedelta(hours=-3)) == "a few hours ago"  #279 (line in Coconut source)
    assert F.format(Time.hours(1), timedelta(minutes=90)) == "1.5"  #280 (line in Coconut source)



def test_diff_components():  #283 (line in Coconut source)
    assert [F.format(Time.diffComponents, n) for n in (59, 60, 90.0, 3600, 86400)] == [  #284 (line in Coconut source)
        "00:00:00:59", "00:00:01:00", "00:00:01:30", "00:01:00:00", "01:00:00:00"]  #285 (line in Coconut source)
    assert F.format((_coconut_op_U25_U2b)(Time.hours(1), Time.days(2)), -5400, 86400) == "1.5 1.00"  #287 (line in Coconut source)



def test_clock():  #290 (line in Coconut source)
    start = TimeSpec(1, 500)  #291 (line in Coconut source)
    assert [F.format(timeSpecs, start, start + n) for n in (12, 1500, 2 * 10**6, 90 * 10**9, 2 * 86400 * 10**9)] == [  #292 (line in Coconut source)
        "12 ns", "1.50 us", "2.00 ms", "1.50 m", "2.00 d"]  #293 (line in Coconut source)
