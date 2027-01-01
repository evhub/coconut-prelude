#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa5a70960

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/tests/test_trifecta.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests for Text.Trifecta, which begin with Haskell's.
"""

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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
from math import isclose  #6 (line in Coconut source)

from prelude import Just  #8 (line in Coconut source)
from prelude import Left  #8 (line in Coconut source)
from prelude import Nothing  #8 (line in Coconut source)
from prelude import Right  #8 (line in Coconut source)
from prelude import alt  #8 (line in Coconut source)
from prelude import do  #8 (line in Coconut source)
from prelude import fail  #8 (line in Coconut source)
from prelude import mempty  #8 (line in Coconut source)
from prelude import pure  #8 (line in Coconut source)
from prelude import unIO  #8 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #9 (line in Coconut source)
from prelude import _coconut_op_U3c_U7c_U3e  #9 (line in Coconut source)
from prelude import _coconut_op_U2a_U3e  #9 (line in Coconut source)
from prelude import _coconut_op_U3c_U2a  #9 (line in Coconut source)
from prelude.Prettyprinter import pretty  #10 (line in Coconut source)
from prelude.Prettyprinter.Render.Terminal import renderStrict  #11 (line in Coconut source)
import prelude.Prettyprinter as P  #12 (line in Coconut source)
from prelude.Test.QuickCheck import arbitraryASCIIChar  #13 (line in Coconut source)
from prelude.Test.QuickCheck import assertProperty  #13 (line in Coconut source)
from prelude.Test.QuickCheck import forAll  #13 (line in Coconut source)
from prelude.Text.Parsec import parse as parsec  #14 (line in Coconut source)
import prelude.Text.Parsec as Parsec  #15 (line in Coconut source)
import prelude.Text.Parsec.Expr as ParsecExpr  #16 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Text.Trifecta")  # NOQA (all of it is tested)  #17 (line in Coconut source)
from prelude.Text.Trifecta import *  # NOQA (all of it is tested)  #17 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #17 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Text.Trifecta.Expr")  # NOQA (all of it is tested)  #18 (line in Coconut source)
from prelude.Text.Trifecta.Expr import *  # NOQA (all of it is tested)  #18 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (all of it is tested)  #18 (line in Coconut source)


@_coconut_tco  #21 (line in Coconut source)
def parsed(p: T.Any, s: _coconut.typing.Union[str, bytes]) -> T.Any:  #21 (line in Coconut source)
    """What a parser gives, or its error as lines of text."""  #22 (line in Coconut source)
    return _coconut_tail_call_of(foldResult)(  #23 (line in Coconut source)
        lambda e: [row.rstrip() for row in str(e.errDoc).split("\n")],  #24 (line in Coconut source)
        ident,  #25 (line in Coconut source)
        runParser(p, mempty, s))  #26 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parsed)  #21 (line in Coconut source)


@_coconut_tco  #30 (line in Coconut source)
def fails(p: T.Any, s: str) -> bool:  #30 (line in Coconut source)
    return _coconut_tail_call_of((isinstance))(parsed(p, s), list)  #30 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fails)  #30 (line in Coconut source)


def test_haskells_properties() -> None:  #33 (line in Coconut source)
    @_coconut_tco  #34 (line in Coconut source)
    def _coconut_lambda_0(s: str):  #34 (line in Coconut source)
        return _coconut_tail_call_of(fails)(fail("fail"), s)  #34 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"str": lambda: str})  #34 (line in Coconut source)



    assertProperty(_coconut_lambda_0)  #34 (line in Coconut source)
    def _coconut_lambda_1(s: str):  #35 (line in Coconut source)
        return parsed(mempty, s) == mempty  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"str": lambda: str})  #35 (line in Coconut source)



    assertProperty(_coconut_lambda_1)  #35 (line in Coconut source)
    given = _coconut_partial(forAll, arbitraryASCIIChar)  #36 (line in Coconut source)
    assertProperty(given(lambda x: given(lambda y: (  #37 (line in Coconut source)
        parsed((_coconut_op_U2a_U3e)(notFollowedBy(char(y)), anyChar), x) == x if x != y  #38 (line in Coconut source)
        else fails((_coconut_op_U2a_U3e)(notFollowedBy(char(y)), anyChar), x)))))  #39 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #41 (line in Coconut source)
        if TYPE_CHECKING:  #41 (line in Coconut source)
            y = _coconut.typing.cast(_coconut.typing.Any, None)  #41 (line in Coconut source)
        else:  #41 (line in Coconut source)
            try: y = _coconut_lambda_locals_0['y'] if 'y' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #41 (line in Coconut source)
            except _coconut.NameError: pass  #41 (line in Coconut source)
        @_coconut_tco  #41 (line in Coconut source)
        def _coconut_lambda_2(s: str):  #41 (line in Coconut source)
            return _coconut_tail_call_of(fails)((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(  #41 (line in Coconut source)
                anyChar, notFollowedBy(char(y))), char(y)), s)  #42 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None, lambda: {"str": lambda: str})  #41 (line in Coconut source)




        return _coconut_lambda_2  #41 (line in Coconut source)
    assertProperty(given(lambda y: _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or  #41 (line in Coconut source)
        (lambda: (lambda: y, )))))  #42 (line in Coconut source)
    assertProperty(given(lambda x: not fails((_coconut_op_U3c_U7c_U3e)(  #44 (line in Coconut source)
        notFollowedBy(char(x)), ((_coconut_op_U2a_U3e)(char(x), pure(())))), x)))  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_haskells_properties)  #33 (line in Coconut source)


@do  #49 (line in Coconut source)
@_coconut_lazy_annotated  #50 (line in Coconut source)
async def assignment() -> Parser[(_coconut.typing.Tuple[str, int])]:  #50 (line in Coconut source)
    name = await identifier(emptyIdents)  #51 (line in Coconut source)
    await symbolic("=")  #52 (line in Coconut source)
    n = await natural  #53 (line in Coconut source)
    return pure((name, n))  #54 (line in Coconut source)



def test_errors() -> None:  #57 (line in Coconut source)
    assert parsed(assignment(), "width = 3") == ("width", 3)  #58 (line in Coconut source)
    assert parsed(assignment(), "width 3") == [  #59 (line in Coconut source)
        '(interactive):1:7: error: expected: "="',  #60 (line in Coconut source)
        "1 | width 3<EOF>",  #61 (line in Coconut source)
        "  |       ^"]  #62 (line in Coconut source)
    # columns are where one sees them, also after tabs and other characters
    assert parsed(assignment(), "é = \tb\nc") == [  #65 (line in Coconut source)
        "(interactive):1:9: error: expected: natural",  #66 (line in Coconut source)
        "1 | é =     b",  #67 (line in Coconut source)
        "  |         ^"]  #68 (line in Coconut source)
    assert parsed((_coconut_op_U2a_U3e)(whiteSpace, assignment()), "\n\n a") == [  #70 (line in Coconut source)
        '(interactive):3:3: error: unexpected EOF, expected: "=", letter or digit',  #71 (line in Coconut source)
        "3 |  a<EOF>",  #72 (line in Coconut source)
        "  |   ^"]  #73 (line in Coconut source)
    assert parsed((_coconut_op_U3c_U7c_U3e)(fail("this is no good"), char("a")), "b")[0] == (  #75 (line in Coconut source)
        '(interactive):1:1: error: this is no good, expected: "a"')  #76 (line in Coconut source)
    assert parsed(raiseErr(Err()), "")[0] == (  #78 (line in Coconut source)
        "(interactive):1:1: error: unspecified error")  #79 (line in Coconut source)
    assert parsed(raiseErr(Err(pretty("bad"), [pretty("a note"),])), "x") == [  #81 (line in Coconut source)
        "(interactive):1:1: error: bad", "1 | x<EOF>", "  | ^", "a note"]  #82 (line in Coconut source)
    assert parsed(many(pure(1)), "")[0] == (  #84 (line in Coconut source)
        "(interactive):1:1: error: 'many' applied to a parser that accepted an empty")  #85 (line in Coconut source)
    # as in Haskell, try_ also drops what the error was
    reserved = parsed(identifier(haskellIdents), "let")  #88 (line in Coconut source)
    assert reserved[0] == "(interactive):1:1: error: unspecified error", TYPE_CHECKING or _coconut_assert_msg('reserved[0] == "(interactive):1:1: error: unspecified error"', 'reserved[0]', reserved[0])  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_errors)  #57 (line in Coconut source)


def test_choices() -> None:  #92 (line in Coconut source)
    # without try_, there's no going back
    assert parsed((_coconut_op_U3c_U7c_U3e)(string("ab"), string("ac")), "ac") == "ac"  #94 (line in Coconut source)
    both = (_coconut_op_U2a_U3e)(char("a"), char("b"))  #95 (line in Coconut source)
    assert (  #96 (line in Coconut source)
        fails((_coconut_op_U3c_U7c_U3e)(both, char("a")), "ac") and parsed((_coconut_op_U3c_U7c_U3e)(try_(both), char("a")), "ac") == "a")  #97 (line in Coconut source)
    assert parsed((_coconut_op_U2a_U3e)(lookAhead(both), many(anyChar)), "abc") == ["a", "b", "c"]  #99 (line in Coconut source)
    assert parsed(optional(digit), "a") == Nothing() and parsed(optional(digit), "1") == (  #100 (line in Coconut source)
        Just("1"))  #101 (line in Coconut source)
    assert parsed((_coconut_op_U3c_U3e)(string("a"), string("b")), "ab") == "ab"  #103 (line in Coconut source)
    assert parsed(chainl1(natural, char("-").__fmap__(const((_coconut_minus)))), "9-3-2") == 4  #104 (line in Coconut source)
    assert parsed(chainr1(natural, char("-").__fmap__(const((_coconut_minus)))), "9-3-2") == 8  #105 (line in Coconut source)
    assert parsed(chainl(natural, char("-").__fmap__(const((_coconut_minus))), 7), "") == 7 == parsed(  #106 (line in Coconut source)
        chainr(natural, char("-").__fmap__(const((_coconut_minus))), 7), "")  #107 (line in Coconut source)
    assert parsed((_coconut_op_U3c_U2a)(surroundedBy(letter, char("|")), skipOptional(digit)), "|a|1") == "a"  #109 (line in Coconut source)
    assert (  #110 (line in Coconut source)
        parsed(sepBy(letter, tab), "a\tb") == ["a", "b"]  #111 (line in Coconut source)
        and parsed(newline, "\n") == "\n")  #112 (line in Coconut source)
    assert parsed((_coconut_op_U2a_U3e)(spaces, upper), " \n A") == "A" and fails(eof, "a")  #114 (line in Coconut source)
    assert parsed(many((_coconut_op_U3c_U7c_U3e)(noneOf("x"), notChar("y"))), "abcx") == [*"abcx",]  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_choices)  #92 (line in Coconut source)


def test_many_is_stack_safe() -> None:  #118 (line in Coconut source)
    assert len(parsed(many((_coconut_op_U3c_U7c_U3e)(letter, digit)), "a1" * 5000)) == 10000  #119 (line in Coconut source)
    nested = (_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(char("("), lazy(lambda: nested)), char(")")), pure(0))  #120 (line in Coconut source)
    assert parsed(nested, "(" * 5000 + ")" * 5000) == 0  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_many_is_stack_safe)  #118 (line in Coconut source)


def test_numbers() -> None:  #124 (line in Coconut source)
    assert parsed(many(natural), "12 0x1F 0o17 007 ") == [12, 31, 15, 7]  #125 (line in Coconut source)
    assert (  #126 (line in Coconut source)
        parsed(many(integer), "-12 +3 4") == [-12, 3, 4] and parsed(integer_, "-5") == -5)  #127 (line in Coconut source)
    assert parsed(commaSep(integerOrDouble), "1, -2.5, 3e2, 0x10,0.5 , +4,0") == [  #129 (line in Coconut source)
        Left(1), Right(-2.5), Right(300.0), Left(16), Right(0.5), Left(4), Left(0)]  #130 (line in Coconut source)
    assert parsed(naturalOrDouble, "1.5e-3") == Right(0.0015)  #132 (line in Coconut source)
    assert isclose(parsed(double, "3.14"), 3.14) and fails(double, "3")  #133 (line in Coconut source)
    assert parsed(scientific, "1.50e10") == 15 * 10**9  #134 (line in Coconut source)
    assert (parsed(decimal, "12"), parsed(hexadecimal, "xff"), parsed(octal, "o17")) == (  #135 (line in Coconut source)
        12, 255, 15)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_numbers)  #124 (line in Coconut source)


def test_strings() -> None:  #140 (line in Coconut source)
    assert (  #141 (line in Coconut source)
        parsed(stringLiteral, r'"a\n\65\&b\x41\ESC\SOH\^A\   \c"')  #142 (line in Coconut source)
        == "a\nAbA\x1b\x01\x01c")  #143 (line in Coconut source)
    assert parsed(stringLiteral_, r"'it\'s'") == "it's"  #145 (line in Coconut source)
    assert parsed(charLiteral, r"'\t'") == "\t" and parsed(charLiteral, "'a'") == "a"  #146 (line in Coconut source)
    assert parsed(stringLiteral, r'"a\q"') == [  #147 (line in Coconut source)
        '(interactive):1:4: error: expected: "&", escape code, space',  #148 (line in Coconut source)
        r'1 | "a\q"<EOF>',  #149 (line in Coconut source)
        "  |    ^"]  #150 (line in Coconut source)
    assert "out-of-range" in parsed(stringLiteral, r'"\9999999"')[0]  #152 (line in Coconut source)
    assert parsed(stringLiteral, '"a') == [  #153 (line in Coconut source)
        "(interactive):1:3: error: unexpected EOF, expected: end of string,",  #154 (line in Coconut source)
        "    string character",  #155 (line in Coconut source)
        '1 | "a<EOF>',  #156 (line in Coconut source)
        "  |   ^"]  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_strings)  #140 (line in Coconut source)


def test_space() -> None:  #161 (line in Coconut source)
    words = many(symbol("x"))  #162 (line in Coconut source)
    haskell = buildSomeSpaceParser(skipSome(space), haskellCommentStyle)  #163 (line in Coconut source)
    java = buildSomeSpaceParser(skipSome(space), javaCommentStyle)  #164 (line in Coconut source)
    assert parsed((_coconut_op_U3c_U2a)(withSomeSpace(haskell, words), eof), "x {- a {- b -} c -} x -- x\nx") == [  #165 (line in Coconut source)
        "x",  #166 (line in Coconut source)
        ] * 3  #167 (line in Coconut source)
    assert parsed((_coconut_op_U3c_U2a)(withSomeSpace(java, words), eof), "x /* /* * */ x // x") == ["x", "x"]  #168 (line in Coconut source)
    assert parsed((_coconut_op_U3c_U2a)(withSomeSpace(haskell, words), eof), "x {- a {- b -} c")[0] == (  #169 (line in Coconut source)
        "(interactive):1:17: error: unexpected EOF, expected: end of comment")  #170 (line in Coconut source)
    assert parsed((_coconut_op_U3c_U2a)((_coconut_op_U3c_U2a)(unlined(words), newline), char("x")), "x  x \nx") == ["x", "x"]  #172 (line in Coconut source)
    assert parsed(unspaced(words), "x x") == ["x",]  #173 (line in Coconut source)
    # afterwards, space is what it was before
    assert parsed((_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(unspaced(symbol("x")), spaces), words), eof), "x x\nx\n") == [  #175 (line in Coconut source)
        "x",  #176 (line in Coconut source)
        "x"]  #177 (line in Coconut source)
    assert (  #179 (line in Coconut source)
        parsed((_coconut_op_U2a_U3e)(reserve(haskellIdents, "let"), identifier(haskellIdents)), "let x#")  #180 (line in Coconut source)
        == "x#")  #181 (line in Coconut source)
    assert parsed(reserve(emptyIdents, "let"), "lets")[0] == (  #183 (line in Coconut source)
        "(interactive):1:1: error: unspecified error")  #184 (line in Coconut source)
    assert parsed(many(identifier(emptyOps)), "+ >>= ") == ["+", ">>="]  #186 (line in Coconut source)
    assert parsed(semiSep(parens(braces(angles(brackets(natural))))), "({<[1]>}); ({<[ 2 ]>})") == [  #187 (line in Coconut source)
        1, 2]  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_space)  #161 (line in Coconut source)


table = [[  #192 (line in Coconut source)
        Prefix(symbol("-").__fmap__(const((_coconut_minus)))),  #194 (line in Coconut source)
        Postfix(symbol("!").__fmap__(const((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))))],  #195 (line in Coconut source)
    [Infix(symbol("^").__fmap__(const((_coconut.operator.pow))), AssocRight()),],  #197 (line in Coconut source)
    [Infix(symbol("*").__fmap__(const((_coconut.operator.mul))), AssocLeft()),], [  #198 (line in Coconut source)
        Infix(symbol("+").__fmap__(const((_coconut.operator.add))), AssocLeft()),  #200 (line in Coconut source)
        Infix(symbol("-").__fmap__(const((_coconut_minus))), AssocLeft())],  #201 (line in Coconut source)
    [Infix(symbol("<").__fmap__(const((_coconut.operator.lt))), AssocNone()),]]  #203 (line in Coconut source)
expr = buildExpressionParser(table, (alt)(parens(lazy(lambda: expr)), natural))  #205 (line in Coconut source)


def test_expressions() -> None:  #208 (line in Coconut source)
    sources = ["1 + 2 * -3", "2 ^ 3 ^ 2", "9 - 3 - 2", "(1 + 2!) * 3", "1 + 2 < 4"]  #209 (line in Coconut source)
    assert [parsed((_coconut_op_U3c_U2a)(expr, eof), s) for s in sources] == [-5, 512, 4, 12, True]  #210 (line in Coconut source)
    assert "ambiguous use of a non-associative operator" in " ".join(  #211 (line in Coconut source)
        parsed((_coconut_op_U3c_U2a)(expr, eof), "1 < 2 < 3"))  #212 (line in Coconut source)
    assert parsed(expr, "1 +\n  x") == [  #214 (line in Coconut source)
        '(interactive):2:3: error: expected: "(", natural',  #215 (line in Coconut source)
        "2 |   x<EOF>",  #216 (line in Coconut source)
        "  |   ^"]  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_expressions)  #208 (line in Coconut source)


def test_parsec_expects_what_an_expression_starts_with() -> None:  #221 (line in Coconut source)
    plus = ParsecExpr.Infix(  #222 (line in Coconut source)
        Parsec.char("+").__fmap__(const((_coconut.operator.add))), ParsecExpr.AssocLeft())  #223 (line in Coconut source)
    number = ParsecExpr.buildExpressionParser([[plus,],], Parsec.digit.__fmap__(int))  #225 (line in Coconut source)
    assert parsec(number, "", "1+2") == Right(3)  #226 (line in Coconut source)
    assert [  #227 (line in Coconut source)
        "operator" in str(parsec((_coconut_op_U3c_U2a)(number, Parsec.eof), "", s)) for s in ("", "1")  #228 (line in Coconut source)
        ] == [False, False]  #229 (line in Coconut source)
    assert "Expect(msg='digit')" in str(parsec(number, "", ""))  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parsec_expects_what_an_expression_starts_with)  #221 (line in Coconut source)


def test_places() -> None:  #233 (line in Coconut source)
    assert delta("ab") == Columns(2, 2) and repr(delta("a\tb")) == repr(Tab(1, 1, 3))  #234 (line in Coconut source)
    assert repr(delta("é\nab")) == repr(Lines(1, 2, 5, 2))  #235 (line in Coconut source)
    assert (column(delta("a\tb")), nextTab(3), columnByte(delta("x\na\tb"))) == (9, 8, 3)  #236 (line in Coconut source)

    def splits(a: str, b: str) -> bool:  #238 (line in Coconut source)
        return repr(delta(a + b)) == repr((_coconut_op_U3c_U3e)(delta(a), delta(b)))  #239 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(splits, None, lambda: {"str": lambda: str, "bool": lambda: bool})  #238 (line in Coconut source)


    assertProperty(splits)  #241 (line in Coconut source)
    place = Directed("a.txt", 4, 2, 40, 2)  #242 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(place, delta("b")) == Directed("a.txt", 4, 3, 41, 3)  #243 (line in Coconut source)
    assert str(prettyDelta(place)) == "a.txt:5:3" and rewind(place).size == 38  #244 (line in Coconut source)
    assert near(place, rewind(place)) and not near(place, delta("a"))  #245 (line in Coconut source)
    assert Columns(1, 2) < Columns(0, 3) and bytes_("é") == 2  #246 (line in Coconut source)
    # marks are places to go back to
    twice = mark.__bind__(  #248 (line in Coconut source)
        lambda m: letter.__bind__(  #249 (line in Coconut source)
            lambda a: (_coconut_op_U2a_U3e)(release(m), letter.__fmap__(lambda b: a + b))))  #250 (line in Coconut source)
    assert parsed(twice, "é") == "éé" and parsed((_coconut_op_U2a_U3e)(string("x\n"), twice), "x\néa") == "éé"  #253 (line in Coconut source)
    here = (_coconut_op_U2a_U3e)(many(letter), position)  #254 (line in Coconut source)
    assert parsed(here, "ab1") == Columns(2, 2)  #255 (line in Coconut source)
    assert parseString(here, Directed("f", 0, 0, 0, 0), "a!").__fmap__(((lambda _coconut_obj: _coconut_obj.file) if TYPE_CHECKING else _coconut.operator.attrgetter("file"))) == Success(  #256 (line in Coconut source)
        "f")  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_places)  #233 (line in Coconut source)


def test_slices_and_lines() -> None:  #261 (line in Coconut source)
    assert parsed((_coconut_op_U3c_U2a)(sliced((_coconut_op_U2a_U3e)(many(letter), digit)), eof), "ab1") == "ab1"  #262 (line in Coconut source)
    assert parsed((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(letter, newline), letter), line), "a\nbc\nd") == "bc\n"  #263 (line in Coconut source)
    assert parsed((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(letter, newline), letter), restOfLine), "a\nbc\nd") == "c\n"  #264 (line in Coconut source)
    assert parsed(slicedWith(lambda n, s: (n, s), natural), "012 ") == (12, "012 ")  #265 (line in Coconut source)
    careful = parsed(careted(letter), "ab")  #266 (line in Coconut source)
    assert careful.x == "a" and careful.caret == Caret(Columns(0, 0), "ab")  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_slices_and_lines)  #261 (line in Coconut source)


def drawn(x: T.Any) -> T.List[str]:  #270 (line in Coconut source)
    return [row.rstrip() for row in str(prettyRendering(render(x))).split("\n")]  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawn)  #270 (line in Coconut source)


def test_drawings() -> None:  #274 (line in Coconut source)
    found = parsed((_coconut_op_U2a_U3e)(string("x = "), spanned(sliced(many(letter)))), "x = hello;\n")  #275 (line in Coconut source)
    assert found.x == "hello" and found.__fmap__(len).x == 5  #276 (line in Coconut source)
    assert drawn(found) == ["1 | x = hello;", "  |     ~~~~~"]  #277 (line in Coconut source)
    fix = parsed((_coconut_op_U2a_U3e)(string("x = "), fixiting((_coconut_op_U2a_U3e)(many(letter), pure("bye")))), "x = hello;\n")  #278 (line in Coconut source)
    assert drawn(fix) == ["1 | x = hello;", "  |     ~~~~~", "  |     bye"]  #279 (line in Coconut source)
    assert drawn(parsed((_coconut_op_U2a_U3e)(many(letter), careting), "ab!\n")) == ["1 | ab!", "  |   ^"]  #280 (line in Coconut source)
    # with more on the same line
    assert drawn(addCaret(Columns(0, 0), render(found))) == [  #282 (line in Coconut source)
        "1 | x = hello;", "  | ^   ~~~~~"]  #283 (line in Coconut source)
    # a long line is cut
    long = "a" * 300 + "!" + "b" * 300  #286 (line in Coconut source)
    error = parsed((_coconut_op_U2a_U3e)(many(char("a")), eof), long)  #287 (line in Coconut source)
    assert error[0] == '(interactive):1:301: error: expected: "a", end of input', TYPE_CHECKING or _coconut_assert_msg('error[0] == \'(interactive):1:301: error: expected: "a", end of input\'', 'error[0]', error[0])  #288 (line in Coconut source)
    assert error[1].startswith("1 | <aaa") and "!" in error[1] and len(error[1]) < 90  #289 (line in Coconut source)
    assert error[2].index("^") == error[1].index("!")  #290 (line in Coconut source)
    colors = renderStrict(P.layoutPretty(P.defaultLayoutOptions, prettyRendering(  #291 (line in Coconut source)
        rendered(Columns(0, 0), "a"))))  #292 (line in Coconut source)
    assert colors.startswith("\x1b[0;34m1 |\x1b[0m a")  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_drawings)  #274 (line in Coconut source)


def test_steps() -> None:  #297 (line in Coconut source)
    start = stepParser(sepBy(natural, comma), mempty)  #298 (line in Coconut source)
    first = feed("1, 2\n", start)  #299 (line in Coconut source)
    assert (starve(start), starve(first)) == (Success([]), Success([1, 2]))  #300 (line in Coconut source)
    assert starve(feed(",3", first)) == Success([1, 2, 3])  #301 (line in Coconut source)
    last = feed(b"x\n", feed(",3", first))  #302 (line in Coconut source)
    assert last == StepDone("1, 2\n,3x\n", [1, 2, 3])  #303 (line in Coconut source)
    assert last.__fmap__(len) == StepDone("1, 2\n,3x\n", 3)  #304 (line in Coconut source)
    assert feed("!", last).rope == "1, 2\n,3x\n!"  #305 (line in Coconut source)
    failing = feed("1,\n", feed("y\n", stepParser(natural, mempty)))  #306 (line in Coconut source)
    assert (isinstance)(failing, StepFail) and "expected: natural" in str(  #307 (line in Coconut source)
        failing.error.errDoc)  #308 (line in Coconut source)
    assert stepResult("a", Success(1)) == StepDone("a", 1)  #310 (line in Coconut source)

    shown = _coconut_lambda_partial(foldResult, lambda e: str(e.errDoc), str)  #312 (line in Coconut source)
    p = (_coconut_op_U3c_U2a)(many((_coconut_op_U3c_U7c_U3e)(try_((_coconut_op_U2a_U3e)(letter, letter)), newline)), eof)  #313 (line in Coconut source)

    def same(pieces: T.List[str]) -> bool:  #315 (line in Coconut source)
        """Whether the input's pieces don't matter."""  #316 (line in Coconut source)
        _coconut_where_start_0 = stepParser(p, mempty)  #320 (line in Coconut source)

        return shown(starve(reduce(lambda step, s: feed(s, step), pieces, _coconut_where_start_0))) == shown(  #317 (line in Coconut source)
            runParser(p, mempty, "".join(pieces)))  #318 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(same, None, lambda: {"T": lambda: T, "str": lambda: str, "bool": lambda: bool})  #315 (line in Coconut source)


    assertProperty(same)  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_steps)  #297 (line in Coconut source)


def test_results() -> None:  #325 (line in Coconut source)
    bad = parseString(digit, mempty, "a")  #326 (line in Coconut source)
    assert bad.__alt__(Success(1)) == Success(1) == Success(1).__alt__(bad)  #327 (line in Coconut source)
    both = T.cast(T.Any, bad.__alt__(bad)).error  #328 (line in Coconut source)
    assert str(both.errDoc).count("expected: digit") == 2 and len(both.errDeltas) == 2  #329 (line in Coconut source)
    assert Success((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))).__ap__(Success(1)) == Success(2)  #330 (line in Coconut source)
    assert (isinstance)(Success(1).__bind__(lambda x: bad), Failure)  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_results)  #325 (line in Coconut source)


def test_running(tmp_path: T.Any, capsys: T.Any) -> None:  #334 (line in Coconut source)
    unIO(parseTest(natural, "12"))  #335 (line in Coconut source)
    unIO(parseTest(natural, b"x"))  #336 (line in Coconut source)
    shown = capsys.readouterr().out  #337 (line in Coconut source)
    assert shown.startswith("12\n") and "error" in shown and "\x1b[" in shown  #338 (line in Coconut source)
    path = tmp_path / "n.txt"  #339 (line in Coconut source)
    path.write_text("12 é", encoding="utf-8")  #340 (line in Coconut source)
    assert unIO(parseFromFile(natural, str(path))) == Just(12)  #341 (line in Coconut source)
    assert unIO(parseFromFile((_coconut_op_U3c_U2a)(natural, eof), str(path))) == Nothing()  #342 (line in Coconut source)
    assert "n.txt" in capsys.readouterr().out  #343 (line in Coconut source)
    assert unIO(parseFromFileEx(natural, str(path))) == Success(12)  #344 (line in Coconut source)
    assert parseByteString(natural, mempty, b"7") == Success(7)  #345 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_running)  #334 (line in Coconut source)
