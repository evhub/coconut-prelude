#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6da52bd4

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_pretty_simple.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Text.Pretty.Simple and Debug.Pretty.Simple, mostly with the examples in pretty-simple's documentation."""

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



import pytest  #3 (line in Coconut source)

from prelude import Just  #5 (line in Coconut source)
from prelude import nothing  #5 (line in Coconut source)
from prelude import unIO  #5 (line in Coconut source)
from prelude.Debug.Pretty.Simple import pTrace  #6 (line in Coconut source)
from prelude.Debug.Pretty.Simple import pTraceForceColor  #6 (line in Coconut source)
from prelude.Debug.Pretty.Simple import pTraceIO  #6 (line in Coconut source)
from prelude.Debug.Pretty.Simple import pTraceM  #6 (line in Coconut source)
from prelude.Debug.Pretty.Simple import pTraceShowId  #6 (line in Coconut source)
from prelude.Debug.Pretty.Simple import pTraceShowWith  #6 (line in Coconut source)
from prelude.Text.Pretty.Simple import CheckColor  #14 (line in Coconut source)
from prelude.Text.Pretty.Simple import DoNotEscapeNonPrintable  #14 (line in Coconut source)
from prelude.Text.Pretty.Simple import Literal  #14 (line in Coconut source)
from prelude.Text.Pretty.Simple import NumberLit  #14 (line in Coconut source)
from prelude.Text.Pretty.Simple import Other  #14 (line in Coconut source)
from prelude.Text.Pretty.Simple import Parens  #14 (line in Coconut source)
from prelude.Text.Pretty.Simple import StringLit  #14 (line in Coconut source)
from prelude.Text.Pretty.Simple import defaultOutputOptionsDarkBg  #14 (line in Coconut source)
from prelude.Text.Pretty.Simple import defaultOutputOptionsNoColor as plain  #14 (line in Coconut source)
from prelude.Text.Pretty.Simple import expressionParse  #14 (line in Coconut source)
from prelude.Text.Pretty.Simple import pPrint  #14 (line in Coconut source)
from prelude.Text.Pretty.Simple import pPrintForceColor  #14 (line in Coconut source)
from prelude.Text.Pretty.Simple import pPrintOpt  #14 (line in Coconut source)
from prelude.Text.Pretty.Simple import pPrintString  #14 (line in Coconut source)
from prelude.Text.Pretty.Simple import pShow  #14 (line in Coconut source)
from prelude.Text.Pretty.Simple import pShowNoColor  #14 (line in Coconut source)
from prelude.Text.Pretty.Simple import pStringNoColor  #14 (line in Coconut source)
from prelude.Text.Pretty.Simple import pStringOpt  #14 (line in Coconut source)


class Foo(_coconut.NamedTuple("Foo", [("items", 'object'), ("name", 'str'), ("letter", 'int')])):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('items', 'name', 'letter')  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        items: object  #36 (line in Coconut source)
        name: str  #36 (line in Coconut source)
        letter: int  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (items, name, letter,) = _coconut.data_field_getters(3)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('items', 'name', 'letter'))  #36 (line in Coconut source)
class Bar(_coconut.NamedTuple("Bar", [("barInt", 'int'), ("barA", 'object'), ("barList", 'object')])):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('barInt', 'barA', 'barList')  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        barInt: int  #37 (line in Coconut source)
        barA: object  #37 (line in Coconut source)
        barList: object  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (barInt, barA, barList,) = _coconut.data_field_getters(3)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('barInt', 'barA', 'barList'))  #37 (line in Coconut source)


def lines(*xs: str) -> str:  #40 (line in Coconut source)
    return "\n".join(xs)  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lines)  #40 (line in Coconut source)


@pytest.mark.parametrize("shown, expected", [  #43 (line in Coconut source)
    ("[1,2,3]", lines("[ 1", ", 2", ", 3", "]")),  #44 (line in Coconut source)
    ("Foo 3 \"hello\" 'a'", "Foo 3 \"hello\" 'a'"), (  #45 (line in Coconut source)
        "Just [\"hello\",\"bye\"]",  #47 (line in Coconut source)
        lines("Just", "    [ \"hello\"", "    , \"bye\"", "    ]")),  #48 (line in Coconut source)
    ("[Nothing,Just (1,\"hello\")]", lines(  #50 (line in Coconut source)
        "[ Nothing", ", Just", "    ( 1", "    , \"hello\"", "    )", "]")),  #51 (line in Coconut source)
    ("[Foo [(),()] \"hello\" 'b']", lines(  #53 (line in Coconut source)
        "[ Foo", "    [ ()", "    , ()", "    ] \"hello\" 'b'", "]")),  #54 (line in Coconut source)
    ("[Foo [\"bar\",\"baz\"] \"hello\" 'a',Foo [] \"bye\" 'b']", lines(  #56 (line in Coconut source)
        "[ Foo",  #57 (line in Coconut source)
        "    [ \"bar\"",  #58 (line in Coconut source)
        "    , \"baz\"",  #59 (line in Coconut source)
        "    ] \"hello\" 'a'",  #60 (line in Coconut source)
        ", Foo [] \"bye\" 'b'",  #61 (line in Coconut source)
        "]")),  #62 (line in Coconut source)
    ("Bar {barInt = 1, barA = [10,11], barList = [Foo 1.1 \"\" 'a',Foo 2.2 \"hello\" 'b']}", lines(  #64 (line in Coconut source)
        "Bar",  #65 (line in Coconut source)
        "    { barInt = 1",  #66 (line in Coconut source)
        "    , barA =",  #67 (line in Coconut source)
        "        [ 10",  #68 (line in Coconut source)
        "        , 11",  #69 (line in Coconut source)
        "        ]",  #70 (line in Coconut source)
        "    , barList =",  #71 (line in Coconut source)
        "        [ Foo 1.1 \"\" 'a'",  #72 (line in Coconut source)
        "        , Foo 2.2 \"hello\" 'b'",  #73 (line in Coconut source)
        "        ]",  #74 (line in Coconut source)
        "    }")),  #75 (line in Coconut source)
    ("B (B A)", "B ( B A )"),  #77 (line in Coconut source)
    ("B (B (B A))", lines("B", "    ( B ( B A ) )")),  #78 (line in Coconut source)
    ("B (B (B (B A)))", lines("B", "    ( B", "        ( B ( B A ) )", "    )")),  #79 (line in Coconut source)
    ("B (C [A,A] [B A,B (B (B A))])", lines(  #80 (line in Coconut source)
        "B",  #81 (line in Coconut source)
        "    ( C",  #82 (line in Coconut source)
        "        [ A",  #83 (line in Coconut source)
        "        , A",  #84 (line in Coconut source)
        "        ]",  #85 (line in Coconut source)
        "        [ B A",  #86 (line in Coconut source)
        "        , B",  #87 (line in Coconut source)
        "            ( B ( B A ) )",  #88 (line in Coconut source)
        "        ]",  #89 (line in Coconut source)
        "    )")),  #90 (line in Coconut source)
    ("(1,(2,\"foo\\nbar\\nbaz\",3))", lines(  #92 (line in Coconut source)
        "( 1",  #93 (line in Coconut source)
        ",",  #94 (line in Coconut source)
        "    ( 2",  #95 (line in Coconut source)
        "    , \"foo",  #96 (line in Coconut source)
        "      bar",  #97 (line in Coconut source)
        "      baz\"",  #98 (line in Coconut source)
        "    , 3",  #99 (line in Coconut source)
        "    )",  #100 (line in Coconut source)
        ")")),  #101 (line in Coconut source)
    ("(1,(2,foo\nbar\nbaz,3))", lines(  #103 (line in Coconut source)
        "( 1",  #104 (line in Coconut source)
        ",",  #105 (line in Coconut source)
        "    ( 2",  #106 (line in Coconut source)
        "    , foo",  #107 (line in Coconut source)
        "      bar",  #108 (line in Coconut source)
        "      baz",  #109 (line in Coconut source)
        "    , 3",  #110 (line in Coconut source)
        "    )",  #111 (line in Coconut source)
        ")")),  #112 (line in Coconut source)
    ("Baz {unBaz = [\"\\29483\",\"\\29356\"]}", lines(  #114 (line in Coconut source)
        "Baz",  #115 (line in Coconut source)
        "    { unBaz =",  #116 (line in Coconut source)
        "        [ \"猫\"",  #117 (line in Coconut source)
        "        , \"犬\"",  #118 (line in Coconut source)
        "        ]",  #119 (line in Coconut source)
        "    }")),  #120 (line in Coconut source)
    ("\"tabs \\b and \\t\"", "\"tabs \\x8 and \\x9\"")])  #122 (line in Coconut source)
def test_layout(shown, expected):  #124 (line in Coconut source)
    assert pStringNoColor(shown) == expected  #125 (line in Coconut source)



@pytest.mark.parametrize("shown", [  #128 (line in Coconut source)
    "2019-02-18 20:56:24.265489 UTC",  #129 (line in Coconut source)
    "a7ed86f7-7f2c-4be5-a760-46a3950c2abf",  #130 (line in Coconut source)
    "192.168.0.1:8000",  #131 (line in Coconut source)
    "A @\"type\" 1",  #132 (line in Coconut source)
    "2+2",  #133 (line in Coconut source)
    "1.0e-2",  #134 (line in Coconut source)
    "0x1b",  #135 (line in Coconut source)
    "",  #136 (line in Coconut source)
    "f' x1 _y"])  #137 (line in Coconut source)
def test_odd_instances(shown):  #139 (line in Coconut source)
    assert pStringNoColor(shown) == shown  #140 (line in Coconut source)



def test_values():  #143 (line in Coconut source)
    assert pShowNoColor([Just((1, "hello")), nothing]) == pStringNoColor(  #144 (line in Coconut source)
        "[Just (1,\"hello\"),Nothing]")  #145 (line in Coconut source)
    assert pShowNoColor(Bar(1, [10, 11], [Foo([], "bye", 2),])) == lines(  #147 (line in Coconut source)
        "Bar 1",  #148 (line in Coconut source)
        "    [ 10",  #149 (line in Coconut source)
        "    , 11",  #150 (line in Coconut source)
        "    ]",  #151 (line in Coconut source)
        "    [ Foo [] \"bye\" 2 ]")  #152 (line in Coconut source)



def test_options():  #156 (line in Coconut source)
    ast = "AST [] [Def ((3,1),(5,30)) (Id \"fact'\" \"fact'\") [] (Forall ((3,9),(3,26)) [((Id \"n\" \"n_0\"),KPromote (TyCon (Id \"Nat\" \"Nat\")))])]"  #157 (line in Coconut source)
    assert pStringOpt(plain._replace(outputOptionsCompact=True), ast) == lines(  #158 (line in Coconut source)
        "AST []",  #159 (line in Coconut source)
        "    [ Def",  #160 (line in Coconut source)
        "        ( ( 3, 1 ), ( 5, 30 ) )",  #161 (line in Coconut source)
        "        ( Id \"fact'\" \"fact'\" ) []",  #162 (line in Coconut source)
        "        ( Forall",  #163 (line in Coconut source)
        "            ( ( 3, 9 ), ( 3, 26 ) )",  #164 (line in Coconut source)
        "            [ ( ( Id \"n\" \"n_0\" ), KPromote ( TyCon ( Id \"Nat\" \"Nat\" ) ) ) ]",  #165 (line in Coconut source)
        "        )",  #166 (line in Coconut source)
        "    ]")  #167 (line in Coconut source)
    assert pStringOpt(plain._replace(outputOptionsCompact=True), "[(\"id\",123),(\"state\",1),(\"pass\",1),(\"tested\",100),(\"time\",12345)]") == lines(  #169 (line in Coconut source)
        "[",  #170 (line in Coconut source)
        "    ( \"id\", 123 ),",  #171 (line in Coconut source)
        "    ( \"state\", 1 ),",  #172 (line in Coconut source)
        "    ( \"pass\", 1 ),",  #173 (line in Coconut source)
        "    ( \"tested\", 100 ),",  #174 (line in Coconut source)
        "    ( \"time\", 12345 )",  #175 (line in Coconut source)
        "]")  #176 (line in Coconut source)
    assert pStringOpt(  #178 (line in Coconut source)
        plain._replace(outputOptionsCompactParens=True), "B (C [A,A] [B A,B (B (B A))])"  #179 (line in Coconut source)
        ) == lines(  #180 (line in Coconut source)
        "B",  #181 (line in Coconut source)
        "    ( C",  #182 (line in Coconut source)
        "        [ A",  #183 (line in Coconut source)
        "        , A ]",  #184 (line in Coconut source)
        "        [ B A",  #185 (line in Coconut source)
        "        , B",  #186 (line in Coconut source)
        "            ( B ( B A ) ) ] )")  #187 (line in Coconut source)
    assert pStringOpt(plain._replace(outputOptionsInitialIndent=3), "B (B (B (B A)))") == lines(  #189 (line in Coconut source)
        "   B", "       ( B", "           ( B ( B A ) )", "       )")  #190 (line in Coconut source)
    assert pStringOpt(plain._replace(outputOptionsIndentAmount=1), "Just (1,2)") == lines(  #192 (line in Coconut source)
        "Just", " ( 1", " , 2", " )")  #193 (line in Coconut source)



def test_string_styles():  #197 (line in Coconut source)
    shown = "\"\\233 \\t \\n\""  #198 (line in Coconut source)
    assert [  #199 (line in Coconut source)
        pStringOpt(plain._replace(outputOptionsStringStyle=style), shown)  #200 (line in Coconut source)
        for style in (Literal(), DoNotEscapeNonPrintable())  #201 (line in Coconut source)
        ] == [shown, "\"é \t \n\""]  #202 (line in Coconut source)



def test_unbalanced():  #205 (line in Coconut source)
    assert expressionParse("(1 \"a") == [  #206 (line in Coconut source)
        Parens([[NumberLit("1"), Other(" "), StringLit("a")],]),]  #207 (line in Coconut source)
    assert expressionParse("a, b") == [Other("a"),]  #209 (line in Coconut source)
    assert expressionParse("([x)y") == expressionParse("([x])y")  #210 (line in Coconut source)
    assert expressionParse("x) y") == [Other("x"),]  #211 (line in Coconut source)



def test_color(capsys):  #214 (line in Coconut source)
    assert pStringNoColor("[1]") == "[ 1 ]"  #215 (line in Coconut source)
    assert pShow([1,]) == (  #216 (line in Coconut source)
        "\x1b[0;1;95m[\x1b[0m \x1b[0;1;92m1\x1b[0m \x1b[0;1;95m]\x1b[0m")  #217 (line in Coconut source)
    unIO(pPrint([1,]))  #219 (line in Coconut source)
    unIO(pPrintForceColor([1,]))  #220 (line in Coconut source)
    unIO(pPrintString("(1)"))  #221 (line in Coconut source)
    unIO(pPrintOpt(CheckColor(), defaultOutputOptionsDarkBg, "a"))  #222 (line in Coconut source)
    assert capsys.readouterr().out == lines("[ 1 ]", pShow([1,]), "( 1 )", "\"a\"", "")  #223 (line in Coconut source)



def test_nested_colors():  #226 (line in Coconut source)
    # each depth has the next color, and commas are in their brackets' color:
    codes = [  #228 (line in Coconut source)
        part.split("m")[0]  #229 (line in Coconut source)
        for part in pShow([(1, [2,]),]).split("\x1b[")  #230 (line in Coconut source)
        if part[-1:] in ("[", "]", "(", ")", ",")]  #231 (line in Coconut source)
    assert codes == [  #233 (line in Coconut source)
        "0;1;95", "0;1;96", "0;1;96", "0;1;93", "0;1;93", "0;1;96", "0;1;95"]  #234 (line in Coconut source)



def test_deep():  #238 (line in Coconut source)
    assert pStringNoColor("B (" * 60 + "1" + ")" * 60).count("\n") == 2 * 59 - 1  #239 (line in Coconut source)



def test_debug(capsys):  #242 (line in Coconut source)
    assert pTrace("[1]", 5) == 5  #243 (line in Coconut source)
    assert pTraceShowId((1, 2)) == (1, 2)  #244 (line in Coconut source)
    assert pTraceShowWith((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), 3) == 3  #245 (line in Coconut source)
    unIO(pTraceIO("(x)"))  #246 (line in Coconut source)
    pTraceM("m")  #247 (line in Coconut source)
    pTraceForceColor("7", ())  #248 (line in Coconut source)
    assert capsys.readouterr().err == lines(  #249 (line in Coconut source)
        "[ 1 ]", "( 1", ", 2", ")", "4", "( x )", "m", "\x1b[0;1;92m7\x1b[0m", "")  #250 (line in Coconut source)
