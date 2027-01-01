#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x237ffd6e

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_doclayout.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests for Text.DocLayout, most of them doclayout's own.
"""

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



import pytest  #5 (line in Coconut source)

from prelude import Just  #7 (line in Coconut source)
from prelude import nothing  #7 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #7 (line in Coconut source)
from prelude import show  #7 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Text.DocLayout")  # NOQA (all of it is tested)  #8 (line in Coconut source)
from prelude.Text.DocLayout import *  # NOQA (all of it is tested)  #8 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #8 (line in Coconut source)
from prelude.Text.DocLayout import _coconut_op_U3c_U2b_U3e  #9 (line in Coconut source)
from prelude.Text.DocLayout import _coconut_op_U24_U24  #9 (line in Coconut source)
from prelude.Text.DocLayout import _coconut_op_U24_U2b_U24  #9 (line in Coconut source)
from prelude.Text.DocLayout.ANSIFont import Font  #10 (line in Coconut source)
from prelude.Text.DocLayout.ANSIFont import renderFont  #10 (line in Coconut source)
from prelude.Text.DocLayout.ANSIFont import renderOSC8  #10 (line in Coconut source)
from prelude.Text.DocLayout.ANSIFont import RWeight  #10 (line in Coconut source)
from prelude.Text.DocLayout.ANSIFont import baseFont  #10 (line in Coconut source)
from prelude.Text.DocLayout.ANSIFont import Bold  #17 (line in Coconut source)
from prelude.Text.DocLayout.ANSIFont import _coconut_op_U7e_U3e  #17 (line in Coconut source)
from prelude.Text.DocLayout.Attributed import Attr  #18 (line in Coconut source)
from prelude.Text.DocLayout.Attributed import Attributed  #18 (line in Coconut source)
from prelude.Text.Read import readMaybe  #19 (line in Coconut source)


@_coconut_tco  #22 (line in Coconut source)
def _table() -> Doc:  #22 (line in Coconut source)
    @_coconut_tco  #22 (line in Coconut source)
    def _coconut_where_row_0(x: str, y: str, z: str) -> Doc:  #23 (line in Coconut source)
        return _coconut_tail_call_of(hcat)([  #25 (line in Coconut source)
            rblock(4, x), lblock(3, " | "), cblock(4, y), lblock(3, " | "), lblock(4, z)])  #26 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_row_0, None, lambda: {"str": lambda: str, "Doc": lambda: Doc})  #25 (line in Coconut source)


    return _coconut_tail_call_of((_coconut_op_U24_U24))((_coconut_op_U24_U24)(_coconut_where_row_0("aa", "bb", "cc"), _coconut_where_row_0("----", "----", "----")), _coconut_where_row_0("dd", "ee", "ff"))  #23 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_table)  #22 (line in Coconut source)


def _lines(*lines: str) -> _coconut.typing.Sequence[Attributed]:  #30 (line in Coconut source)
    return [Attributed([Attr(nothing, baseFont, line),]) for line in lines]  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lines)  #30 (line in Coconut source)


_cases = [  #35 (line in Coconut source)
    ("lblock with chop", nothing, lblock(4, text("hi there")), "hi t\nhere"),  #36 (line in Coconut source)
    ("chop from the left", nothing, lblock(3, text("abcdefg")), "abc\ndef\ng"),  #37 (line in Coconut source)
    ("chop and combining", nothing, lblock(2, text("ab\u0302cd")), "ab\u0302\ncd"),  #38 (line in Coconut source)
    ("lblock with blank line", nothing, Block(5, _lines("a", "", "b")), "a\nb"),  #39 (line in Coconut source)
    ("nesting doesn't wrap", Just(10), nest(3, text("abcdefghi")), "   abcdefghi"),  #40 (line in Coconut source)
    ("simple vcat", Just(10), vcat(map(chomp, ["aaa", "bbb", "ccc"])), "aaa\nbbb\nccc"), (  #41 (line in Coconut source)
        "vcat with chomp",  #43 (line in Coconut source)
        Just(10), (_coconut_op_U24_U24)((_coconut_op_U24_U24)(  #44 (line in Coconut source)
        chomp("aaa"), chomp("bbb")), chomp("ccc")),  #45 (line in Coconut source)
        "aaa\nbbb\nccc"),  #46 (line in Coconut source)
    ("too long", Just(4), (_coconut_op_U3c_U2b_U3e)("hello", "there"), "hello\nthere"),  #48 (line in Coconut source)
    ("cr", Just(60), (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(text("hello"), cr), "there"), "hello\nthere"),  #49 (line in Coconut source)
    ("x $$ cr", nothing, (_coconut_op_U24_U24)("x", cr), "x\n"), (  #50 (line in Coconut source)
        "wrapping",  #52 (line in Coconut source)
        Just(10),  #53 (line in Coconut source)
        hsep(["hello", "there", "this", "is", "a", "test"]),  #54 (line in Coconut source)
        "hello\nthere this\nis a test"), (  #55 (line in Coconut source)
        "boxes that wrap",  #58 (line in Coconut source)
        Just(50), (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #59 (line in Coconut source)
        lblock(3, "aa"), lblock(3, "bb")), lblock(3, (_coconut_op_U3c_U2b_U3e)("aa", "bbbb"))),  #60 (line in Coconut source)
        "aa bb aa\n      bbb\n      b"), (  #61 (line in Coconut source)
        "prefixed paragraphs",  #64 (line in Coconut source)
        Just(80),  #65 (line in Coconut source)
        prefixed(  #66 (line in Coconut source)
            "> ", (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(((_coconut_op_U3c_U2b_U3e)("foo", "bar")), cr), "baz"), blankline), ((_coconut_op_U3c_U2b_U3e)("bim", "bam")))),  #67 (line in Coconut source)
        "> foo bar\n> baz\n>\n> bim bam"),  #69 (line in Coconut source)
    ("prefixed hsep", nothing, prefixed("> ", hsep(["a", "b", "c"])), "> a b c"),  #71 (line in Coconut source)
    ("nest", nothing, nest(4, "aa\n\nbb\ncc"), "    aa\n\n    bb\n    cc"), (  #72 (line in Coconut source)
        "hang",  #74 (line in Coconut source)
        nothing,  #75 (line in Coconut source)
        ((_coconut_op_U3c_U3e)(  #76 (line in Coconut source)
            hang(4, "  - ", (_coconut_op_U3c_U3e)(chomp("aa\n\nbb\ncc"), cr)),  #77 (line in Coconut source)
            hang(4, "  - ", (_coconut_op_U3c_U3e)(chomp("dd\n"), cr)))),  #78 (line in Coconut source)
        "  - aa\n\n    bb\n    cc\n  - dd\n"), (  #80 (line in Coconut source)
        "align with box",  #83 (line in Coconut source)
        nothing, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #84 (line in Coconut source)
        text("aa"), lblock(2, (_coconut_op_U24_U24)("bb", "cc"))), "dd"),  #85 (line in Coconut source)
        "aabb\n  ccdd"),  #86 (line in Coconut source)
    ("centered", nothing, (_coconut_op_U3c_U3e)(text("aa"), cblock(4, (_coconut_op_U24_U24)("bb", "cc"))), "aa bb\n   cc"),  #88 (line in Coconut source)
    ("blanks at beginning", nothing, (_coconut_op_U3c_U3e)(blanklines(2), "aa"), "\naa"),  #89 (line in Coconut source)
    ("blanks at end", nothing, (_coconut_op_U3c_U3e)(text("aa"), blanklines(2)), "aa\n"), (  #90 (line in Coconut source)
        "several blanks at end",  #92 (line in Coconut source)
        nothing, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #93 (line in Coconut source)
        text("aa"), cr), blanklines(2)), blanklines(0)),  #94 (line in Coconut source)
        "aa\n"), (  #95 (line in Coconut source)
        "nested blanks at end",  #98 (line in Coconut source)
        nothing, (_coconut_op_U3c_U3e)(  #99 (line in Coconut source)
        nest(  #100 (line in Coconut source)
            2, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(nest(3, (_coconut_op_U3c_U3e)(text("aa"), blankline)), cr), blanklines(2))),  #101 (line in Coconut source)
        blanklines(2)),  #102 (line in Coconut source)
        "     aa\n"), (  #103 (line in Coconut source)
        "blanks around cr",  #106 (line in Coconut source)
        nothing, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #107 (line in Coconut source)
        text("aa"), blankline), cr), blankline), "bb"),  #108 (line in Coconut source)
        "aa\n\nbb"), (  #109 (line in Coconut source)
        "hanging wrap",  #112 (line in Coconut source)
        Just(8),  #113 (line in Coconut source)
        vcat(  #114 (line in Coconut source)
            [hang(2, "- ", chomp(hcat(["aaaaa", space, "bbb"]))), hang(2, "- ", "aoeu")]),  #115 (line in Coconut source)
        "- aaaaa\n  bbb\n- aoeu"), (  #117 (line in Coconut source)
        "wrap and blank line",  #120 (line in Coconut source)
        Just(8),  #121 (line in Coconut source)
        hcat(["aaaaa", space, "bbbbb", blankline, "ccccc"]),  #122 (line in Coconut source)
        "aaaaa\nbbbbb\n\nccccc"),  #123 (line in Coconut source)
    ("chomp 1", nothing, (_coconut_op_U3c_U3e)(chomp(hcat([hcat(["aa", space]), blankline])), "bb"), "aabb"),  #125 (line in Coconut source)
    ("chomp 2", nothing, (_coconut_op_U3c_U3e)(chomp((_coconut_op_U3c_U3e)(text("aa"), space)), "bb"), "aabb"),  #126 (line in Coconut source)
    ("chomp 3", nothing, chomp("aa"), "aa"),  #127 (line in Coconut source)
    ("chomp nested", nothing, chomp(nest(3, (_coconut_op_U3c_U3e)(text("aa"), blankline))), "   aa"), (  #128 (line in Coconut source)
        "chomp box",  #130 (line in Coconut source)
        nothing, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #131 (line in Coconut source)
        text("aa"), cr), chomp((_coconut_op_U3c_U3e)(lblock(2, (_coconut_op_U3c_U3e)(text("aa"), blankline)), blankline))),  #132 (line in Coconut source)
        "aa\naa"),  #133 (line in Coconut source)
    ("empty and $$", nothing, (_coconut_op_U24_U24)((_coconut_op_U24_U24)("aa", empty), "bb"), "aa\nbb"), (  #135 (line in Coconut source)
        "table",  #137 (line in Coconut source)
        nothing,  #138 (line in Coconut source)
        _table(),  #139 (line in Coconut source)
        "  aa |  bb  | cc\n---- | ---- | ----\n  dd |  ee  | ff"), (  #140 (line in Coconut source)
        "several components",  #143 (line in Coconut source)
        Just(10),  #144 (line in Coconut source)
        hcat(["aa", space, "bbbbb", "ccccc"]),  #145 (line in Coconut source)
        "aa\nbbbbbccccc"), (  #146 (line in Coconut source)
        "nested and wrapped",  #149 (line in Coconut source)
        Just(10), (_coconut_op_U3c_U3e)(  #150 (line in Coconut source)
        nest(5, hsep(["hi", "there", "my", "friend"])), cr),  #151 (line in Coconut source)
        "     hi\n     there\n     my\n     friend\n"),  #152 (line in Coconut source)
    ("aligned and wrapped", nothing, cblock(7, (_coconut_op_U3c_U2b_U3e)("hi", "there")), "  hi\n there"), (  #154 (line in Coconut source)
        "afterBreak",  #156 (line in Coconut source)
        Just(2), (_coconut_op_U3c_U2b_U3e)(  #157 (line in Coconut source)
        "hi", hcat([afterBreak("!"), afterBreak("?"), "x", afterBreak("?")])),  #158 (line in Coconut source)
        "hi\n!x"), (  #159 (line in Coconut source)
        "breaks and nest",  #162 (line in Coconut source)
        Just(5),  #163 (line in Coconut source)
        hcat(["[", nest(1, (_coconut_op_U24_U24)("aaaaaaaaa", "bbbbbbb")), "]"]),  #164 (line in Coconut source)
        "[aaaaaaaaa\n bbbbbbb]"),  #165 (line in Coconut source)
    ("empty nest", nothing, (_coconut_op_U24_U24)((_coconut_op_U24_U24)("aa", nest(3, empty)), "bb"), "aa\nbb"),  #167 (line in Coconut source)
    ("hsep with empty", nothing, hsep(["a", empty, "b"]), "a b"),  #168 (line in Coconut source)
    ("<+> with empty", nothing, (_coconut_op_U3c_U2b_U3e)((_coconut_op_U3c_U2b_U3e)("a", empty), "b"), "a b"),  #169 (line in Coconut source)
    ("vcat's end", nothing, (_coconut_op_U3c_U3e)(vcat(["aa", "bb"]), "cc"), "aa\nbbcc"),  #170 (line in Coconut source)
    ("vcat of none", nothing, vcat([]), ""), (  #171 (line in Coconut source)
        "nestle",  #173 (line in Coconut source)
        nothing,  #174 (line in Coconut source)
        nestle((_coconut_op_U24_U24)((_coconut_op_U24_U24)(blanklines(2), "aa"), ((_coconut_op_U3c_U3e)(blanklines(2), cr)))),  #175 (line in Coconut source)
        "aa\n"),  #176 (line in Coconut source)
    ("prefixed box", nothing, prefixed("> ", cblock(4, (_coconut_op_U24_U24)("aa", "bb"))), ">  aa\n>  bb"),  #178 (line in Coconut source)
    ("space after empty", nothing, hcat([empty, space, "x"]), "x"),  #179 (line in Coconut source)
    ("hang empty", nothing, hang(5, nowrap("xxx"), empty), "xxx"), (  #180 (line in Coconut source)
        "beforeNonBlank",  #182 (line in Coconut source)
        nothing,  #183 (line in Coconut source)
        (_coconut_op_U24_U24)(((_coconut_op_U3c_U3e)(beforeNonBlank("!!"), " ab")), ((_coconut_op_U3c_U3e)(beforeNonBlank("!!"), "a b"))),  #184 (line in Coconut source)
        " ab\n!!a b"), (  #185 (line in Coconut source)
        "vfill",  #188 (line in Coconut source)
        nothing,  #189 (line in Coconut source)
        hcat([  #190 (line in Coconut source)
            vfill("|"), cblock(5, (_coconut_op_U24_U24)((_coconut_op_U24_U24)("a", "bbb"), "ccccc")), lblock(3, "dd"), vfill("+")]),  #191 (line in Coconut source)
        "|  a  dd +\n| bbb    +\n|ccccc   +"), (  #193 (line in Coconut source)
        "vfill 2",  #196 (line in Coconut source)
        nothing,  #197 (line in Coconut source)
        hcat([  #198 (line in Coconut source)
            vfill("| "),  #199 (line in Coconut source)
            cblock(5, (_coconut_op_U24_U24)("a", "bbb")),  #200 (line in Coconut source)
            vfill(" | "),  #201 (line in Coconut source)
            lblock(2, (_coconut_op_U24_U24)((_coconut_op_U24_U24)("dd", "ee"), "ff")),  #202 (line in Coconut source)
            vfill(" |")]),  #203 (line in Coconut source)
        "|   a   | dd |\n|  bbb  | ee |\n|       | ff |"),  #205 (line in Coconut source)
    ("combining at start", nothing, hcat(["\u0366", space, "a"]), "\u0366 a"), (  #207 (line in Coconut source)
        "newline after cr",  #209 (line in Coconut source)
        nothing,  #210 (line in Coconut source)
        hcat([literal("a"), cr, literal("\nb"), cr, literal("c")]),  #211 (line in Coconut source)
        "a\n\nb\nc"), (  #212 (line in Coconut source)
        "nowrap in a style",  #215 (line in Coconut source)
        Just(4),  #216 (line in Coconut source)
        nowrap(bold(hcat(["aa", space, "bb"]))),  #217 (line in Coconut source)
        "aa bb"), (  #218 (line in Coconut source)
        "nowrap around prefixed",  #221 (line in Coconut source)
        Just(4),  #222 (line in Coconut source)
        nowrap(prefixed("> ", hcat(["aa", space, "bb"]))),  #223 (line in Coconut source)
        "> aa bb"), (  #224 (line in Coconut source)
        "breaking in a style",  #227 (line in Coconut source)
        Just(5), (_coconut_op_U3c_U2b_U3e)(  #228 (line in Coconut source)
        "hi", fg(blue, (_coconut_op_U3c_U2b_U3e)((_coconut_op_U3c_U2b_U3e)("mom", "and"), "dad"))),  #229 (line in Coconut source)
        "hi\nmom\nand\ndad"),  #230 (line in Coconut source)
    ("flush", nothing, nest(4, (_coconut_op_U24_U24)((_coconut_op_U24_U24)("a", flush("b")), "c")), "    a\nb\n    c"),  #232 (line in Coconut source)
    ("vsep", nothing, (_coconut_op_U24_U2b_U24)(vsep(["a", empty, "b"]), "c"), "a\n\nb\n\nc"), (  #233 (line in Coconut source)
        "brackets",  #235 (line in Coconut source)
        nothing,  #236 (line in Coconut source)
        hcat(map(lambda f: f("x"), [braces, brackets, parens, quotes, doubleQuotes])),  #237 (line in Coconut source)
        "{x}[x](x)'x'\"x\"")]  #238 (line in Coconut source)


@pytest.mark.parametrize("limit, doc, expected", [  #243 (line in Coconut source)
    pytest.param(limit, doc, expected, id=name) for name, limit, doc, expected in _cases])  #244 (line in Coconut source)
def test_render(limit, doc, expected):  #246 (line in Coconut source)
    assert render(limit, doc) == expected  #247 (line in Coconut source)



def test_offsets():  #250 (line in Coconut source)
    thing = hcat(["**", "thisIsGoingToBeTooLongAnyway", "**"])  #251 (line in Coconut source)
    assert offset((_coconut_op_U3c_U3e)(nest(3, thing), blankline)) == 35  #252 (line in Coconut source)
    assert offset((_coconut_op_U3c_U3e)(text("hello"), nest(2, "world"))) == 10  #253 (line in Coconut source)
    assert offset((_coconut_op_U3c_U3e)(text("aa"), nest(2, hcat(["bb", cr, "cc"])))) == 4  #254 (line in Coconut source)
    assert (offset((_coconut_op_U3c_U2b_U3e)("a", "bcd")), minOffset((_coconut_op_U3c_U2b_U3e)("a", "bcd"))) == (5, 3)  #255 (line in Coconut source)
    assert offset(hcat([beforeNonBlank("!!"), "a"])) == 3  #256 (line in Coconut source)
    assert offset(hcat([beforeNonBlank("!!"), cr])) == 0  #257 (line in Coconut source)
    assert updateColumn(hcat(["ab", cr, "c"]), 7) == 1  #258 (line in Coconut source)
    assert updateColumn("ab", 7) == 9  #259 (line in Coconut source)
    assert height((_coconut_op_U24_U24)((_coconut_op_U24_U24)("a", "b"), "c")) == 3  #260 (line in Coconut source)



def test_ansi():  #263 (line in Coconut source)
    assert renderANSI(nothing, bold("hi")) == (  #264 (line in Coconut source)
        "\x1b[1m\x1b[23m\x1b[39m\x1b[49m\x1b[24m\x1b[29mhi\x1b[0m\x1b]8;;\x1b\\")  #265 (line in Coconut source)
    assert "\x1b[1m" in renderANSI(nothing, lblock(4, bold(text("hi there"))))  #267 (line in Coconut source)
    linked = renderANSI(  #268 (line in Coconut source)
        nothing, hcat(["see ", link("http://x.y", hcat(["a", link("z", "b")]))]))  #269 (line in Coconut source)
    assert linked == "see \x1b]8;;http://x.y\x1b\\ab\x1b[0m\x1b]8;;\x1b\\", TYPE_CHECKING or _coconut_assert_msg('linked == "see \\x1b]8;;http://x.y\\x1b\\\\ab\\x1b[0m\\x1b]8;;\\x1b\\\\"', 'linked', linked)  #271 (line in Coconut source)
    assert renderFont((_coconut_op_U7e_U3e)(baseFont, RWeight(Bold()))).startswith("\x1b[1m")  #272 (line in Coconut source)
    assert renderOSC8(nothing) == "\x1b]8;;\x1b\\"  #273 (line in Coconut source)
    styled = italic(underlined(strikeout(bg(red, fg(green, "x")))))  #274 (line in Coconut source)
    assert "\x1b[3m\x1b[32m\x1b[41m\x1b[4m\x1b[9mx" in renderANSI(nothing, styled)  #275 (line in Coconut source)



def test_lengths():  #278 (line in Coconut source)
    cases = [  #279 (line in Coconut source)
        ("This is going to be too long anyway", 35),  #280 (line in Coconut source)
        ("Circle\u25EFCircle", 13),  #281 (line in Coconut source)
        ("*a", 2),  #282 (line in Coconut source)
        ("*\uFE0F\u20E3a", 3),  #283 (line in Coconut source)
        ("\u231A", 2),  #284 (line in Coconut source)
        ("\u00A9\uFE0F", 2),  #285 (line in Coconut source)
        ("\u00A9", 1),  #286 (line in Coconut source)
        ("\U0001F170\uFE0F\U0001F1E6\U0001F1E8", 4),  #287 (line in Coconut source)
        ("\U0001F590\U0001F3FF", 2),  #288 (line in Coconut source)
        ("1\U0001F3FF", 3),  #289 (line in Coconut source)
        ("\U0001F468\u200D\u2764\uFE0F\u200D\U0001F468", 2),  #290 (line in Coconut source)
        ("", 0)]  #291 (line in Coconut source)
    assert [realLength(s) for s, _ in cases] == [n for _, n in cases]  #293 (line in Coconut source)
    assert realLengthWideContext("\u5706\u25EF\u5706") == 6  #294 (line in Coconut source)
    assert list(map(charWidth, "a\u5706\u0301")) == [1, 2, 0]  #295 (line in Coconut source)
    assert (isZWJ("\u200D"), isEmojiVariation("\uFE0E"), isSkinToneModifier("a")) == (  #296 (line in Coconut source)
        True, True, False)  #297 (line in Coconut source)



def test_deep():  #301 (line in Coconut source)
    """Docs of many parts don't overflow the stack, however they were joined."""  #302 (line in Coconut source)
    left = reduce((_coconut_op_U3c_U3e), [(_coconut_op_U3c_U2b_U3e)("a", ""),] * 5000, empty)  #303 (line in Coconut source)
    assert render(nothing, left) == "a" * 5000  #304 (line in Coconut source)
    words = hsep(["ab",] * 5000)  #305 (line in Coconut source)
    assert render(Just(5), words) == "\n".join(["ab ab",] * 2500)  #306 (line in Coconut source)
    assert render(Just(5), chomp((_coconut_op_U3c_U3e)(nowrap(words), cr))) == " ".join(["ab",] * 5000)  #307 (line in Coconut source)
    assert offset(words) == 14999  #308 (line in Coconut source)



def test_instances():  #311 (line in Coconut source)
    doc = bold((_coconut_op_U3c_U2b_U3e)("a", "b"))  #312 (line in Coconut source)
    assert show(doc) == (  #313 (line in Coconut source)
        "Styled (RWeight Bold) (Concat (Text 1 \"a\") (Concat BreakingSpace (Text 1 \"b\")))")  #314 (line in Coconut source)
    assert readMaybe(show(doc), Doc) == Just(doc)  #316 (line in Coconut source)
    assert readMaybe(show(baseFont), Font) == Just(baseFont)  #317 (line in Coconut source)
    assert isEmpty((_coconut_op_U3c_U3e)(empty, "")) and not isEmpty(space)  #318 (line in Coconut source)
