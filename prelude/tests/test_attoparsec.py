#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdbe176a7

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../prelude-source/tests/test_attoparsec.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Data.Attoparsec, many of them from the attoparsec package's own test suite."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #3 (line in Coconut source)
from fractions import Fraction  #4 (line in Coconut source)

from prelude import Just  #6 (line in Coconut source)
from prelude import nothing  #6 (line in Coconut source)
from prelude import Left  #6 (line in Coconut source)
from prelude import Right  #6 (line in Coconut source)
from prelude import show  #6 (line in Coconut source)
from prelude import do  #6 (line in Coconut source)
from prelude import unIO  #6 (line in Coconut source)
from prelude import mempty  #6 (line in Coconut source)
from prelude import fmap  #6 (line in Coconut source)
from prelude import IO  #6 (line in Coconut source)
from prelude import _coconut_op_U3c_U24  #6 (line in Coconut source)
from prelude import _coconut_op_U3c_U2a  #6 (line in Coconut source)
from prelude import _coconut_op_U2a_U3e  #6 (line in Coconut source)
from prelude import _coconut_op_U3c_U7c_U3e  #6 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #6 (line in Coconut source)
from prelude.Control.Applicative import many  #10 (line in Coconut source)
from prelude.Control.Applicative import some  #10 (line in Coconut source)
from prelude.Data.Char import isAlpha  #11 (line in Coconut source)
from prelude.Data.Char import isDigit  #11 (line in Coconut source)
from prelude.Data.Char import isSpace  #11 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #12 (line in Coconut source)
from prelude.Test.QuickCheck import isSuccess  #13 (line in Coconut source)
from prelude.Test.QuickCheck import quickCheckResult  #13 (line in Coconut source)
from prelude.Data.Attoparsec.Text import *  # NOQA (every name)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.Text import _coconut_op_U3c_U3f_U3e  #15 (line in Coconut source)
from prelude.Data.Attoparsec.Text import _coconut_op_U2e_U2a_U3e  #15 (line in Coconut source)
from prelude.Data.Attoparsec.Text import _coconut_op_U3c_U2a_U2e  #15 (line in Coconut source)
import prelude.Data.Attoparsec.ByteString as W  #16 (line in Coconut source)
import prelude.Data.Attoparsec.ByteString.Char8 as C  #17 (line in Coconut source)
import prelude.Data.Attoparsec.ByteString.Lazy as WL  #18 (line in Coconut source)
import prelude.Data.Attoparsec.Combinator as AC  #19 (line in Coconut source)
import prelude.Data.Attoparsec.Text.Lazy as L  #20 (line in Coconut source)
from prelude.Data.Attoparsec import Types  #21 (line in Coconut source)


def test_recursive_grammar():  #24 (line in Coconut source)
    nested: T.Any = lazy(lambda: (_coconut_op_U3c_U7c_U3e)(decimal, ((_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(char("["), sepBy(nested, char(","))), char("]")))))  #25 (line in Coconut source)
    assert parseOnly(nested, "[1,[2,3],[]]") == Right([1, [2, 3], []])  #26 (line in Coconut source)
    deep = 3000  #27 (line in Coconut source)
    assert (isinstance)(parseOnly(nested, "[" * deep + "]" * deep), Right)  #28 (line in Coconut source)
    in_bytes: T.Any = W.lazy(lambda: (_coconut_op_U3c_U7c_U3e)(C.decimal, ((_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(W.string(b"["), W.many_(in_bytes)), W.string(b"]")))))  #29 (line in Coconut source)
    assert W.parseOnly(in_bytes, b"[[1]]") == Right([[1,],])  #30 (line in Coconut source)



@do  #33 (line in Coconut source)
async def setting() -> Parser[(_coconut.typing.Tuple[str, int])]:  #34 (line in Coconut source)
    name = await takeWhile1(isAlpha)  #35 (line in Coconut source)
    await skipSpace  #36 (line in Coconut source)
    await char("=")  #37 (line in Coconut source)
    await skipSpace  #38 (line in Coconut source)
    return decimal.__fmap__(lambda n: (name, n))  #39 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(setting)  #33 (line in Coconut source)


def ok(p: T.Any, s: str) -> T.Any:  #42 (line in Coconut source)
    """The result and the rest of the input of a parser that's given all of its input."""  #43 (line in Coconut source)
    _coconut_case_match_to_0 = feed(parse(p, s), "")  #44 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #45 (line in Coconut source)
    if TYPE_CHECKING:  #45 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #45 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #45 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #45 (line in Coconut source)
        rest = _coconut_sentinel  #45 (line in Coconut source)
        x = _coconut_sentinel  #45 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Done):  #45 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Done, 'Done', 2)  # type: _coconut_matched_fields  #45 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #45 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_0[0]  #45 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[1]  #45 (line in Coconut source)
            _coconut_case_match_check_0 = True  #45 (line in Coconut source)
    if _coconut_case_match_check_0:  #45 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #45 (line in Coconut source)
        x = _coconut_match_set_name_x  #45 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #45 (line in Coconut source)
        return (x, rest)  #45 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #46 (line in Coconut source)
        if TYPE_CHECKING:  #46 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #46 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Partial):  #46 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Partial, 'Partial', 1)  # type: _coconut_matched_fields  #46 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #46 (line in Coconut source)
                _coconut_case_match_check_0 = True  #46 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #46 (line in Coconut source)
            return "Partial"  #46 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #47 (line in Coconut source)
        if TYPE_CHECKING:  #47 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #47 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #47 (line in Coconut source)
            _coconut_match_set_name_contexts = _coconut_sentinel  #47 (line in Coconut source)
            _coconut_match_set_name_msg = _coconut_sentinel  #47 (line in Coconut source)
            rest = _coconut_sentinel  #47 (line in Coconut source)
            contexts = _coconut_sentinel  #47 (line in Coconut source)
            msg = _coconut_sentinel  #47 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Fail):  #47 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Fail, 'Fail', 3)  # type: _coconut_matched_fields  #47 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #47 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_2[0]  #47 (line in Coconut source)
                _coconut_match_set_name_contexts = _coconut_match_temp_2[1]  #47 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_2[2]  #47 (line in Coconut source)
                _coconut_case_match_check_0 = True  #47 (line in Coconut source)
        if _coconut_case_match_check_0:  #47 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #47 (line in Coconut source)
            contexts = _coconut_match_set_name_contexts  #47 (line in Coconut source)
            msg = _coconut_match_set_name_msg  #47 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #47 (line in Coconut source)
            return f"{' > '.join(contexts)}: {msg} at {rest!r}"  #47 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #44 (line in Coconut source)
        if TYPE_CHECKING:  #44 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #44 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Done, 2)[0] or Done) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Partial, 1)[0] or Partial) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Fail, 3)[0] or Fail):  #44 (line in Coconut source)
                _coconut.match_already_handled()  #44 (line in Coconut source)
            else:  #44 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #44 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #44 (line in Coconut source)

    raise _coconut_MatchError('match feed(parse(p, s), ""):', _coconut_case_match_to_0)  #44 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(ok)  #42 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def in_pieces(p: T.Any, s: _coconut.typing.Union[str, bytes], size: int=1) -> T.Any:  #50 (line in Coconut source)
    """The result of a parser that's given its input a few characters at a time."""  #51 (line in Coconut source)
    return _coconut_tail_call_of(feed)(reduce(feed, [s[i:i + size] for i in range(size, len(s), size)], parse(p, s[:size])), s[:0])  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(in_pieces)  #50 (line in Coconut source)


def test_running() -> None:  #55 (line in Coconut source)
    assert parseOnly(setting(), "width = 80") == Right(("width", 80))  #56 (line in Coconut source)
    assert parse(setting(), "width = 80;") == Done(";", ("width", 80))  #57 (line in Coconut source)
    assert (isinstance)(parse(setting(), "width = 80"), Partial)  #58 (line in Coconut source)
    assert feed(feed(feed(parse(setting(), "wid"), "th=8"), "0"), "") == Done("", ("width", 80))  #59 (line in Coconut source)
    assert in_pieces(setting(), "width = 80") == Done("", ("width", 80))  #60 (line in Coconut source)
    assert parseOnly(setting(), "width 80") == Left("'=': Failed reading: satisfy")  #61 (line in Coconut source)
    assert parseOnly(setting(), "width") == Left("'=': not enough input")  #62 (line in Coconut source)
# more input goes on the end of what's left
    assert feed(Done("a", 1), "b") == Done("ab", 1) and feed(Fail("a", [], "x"), "b") == Fail("ab", [], "x")  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_running)  #55 (line in Coconut source)


def test_results() -> None:  #67 (line in Coconut source)
    partial = parse(decimal, "1")  #68 (line in Coconut source)
    assert (maybeResult(Done("", 1)), maybeResult(partial), maybeResult(Fail("", [], "x"))) == (  #69 (line in Coconut source)
        Just(1), nothing, nothing)  #70 (line in Coconut source)
    assert (eitherResult(partial), eitherResult(Fail("", ["a", "b"], "x"))) == (  #72 (line in Coconut source)
        Left("Result: incomplete input"), Left("a > b: x"))  #73 (line in Coconut source)
    assert show(Done("a", Just(1))) == 'Done "a" (Just 1)' and show(Fail("a", ["b",], "c")) == 'Fail "a" ["b"] "c"'  #75 (line in Coconut source)
    assert show(Just(partial)) == "Just (Partial _)"  #76 (line in Coconut source)
    assert (feed)(fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), partial), "2 ") == Done(" ", 13) and fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), Fail("", [], "x")) == Fail(  #77 (line in Coconut source)
        "", [], "x")  #78 (line in Coconut source)
    assert compareResults(partial, partial) == nothing and compareResults(Done("", 1), Done("", 1)) == Just(True)  #80 (line in Coconut source)
    assert compareResults(partial, Done("", 1)) == Just(False)  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_results)  #67 (line in Coconut source)


def test_parse_with(capsys: T.Any) -> None:  #84 (line in Coconut source)
    pieces = iter(["th = ", "8", "0", "", "unused"])  #85 (line in Coconut source)
    assert unIO(parseWith(IO(lambda: next(pieces)), setting(), "wid")) == Done("", ("width", 80))  #86 (line in Coconut source)
    assert next(pieces) == "unused"  #87 (line in Coconut source)
    assert parseWith(Just("1 "), decimal, "1") == Just(Done(" ", 11))  #88 (line in Coconut source)
    unIO(parseTest(decimal, "12 "))  #89 (line in Coconut source)
    assert capsys.readouterr().out == 'Done " " 12\n'  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parse_with)  #84 (line in Coconut source)


def test_characters() -> None:  #93 (line in Coconut source)
    assert [ok(p, "ab") for p in (char("a"), notChar("b"), anyChar, satisfy(isAlpha), letter)] == [("a", "b"),] * 5  #94 (line in Coconut source)
    assert ok(char("a"), "b") == "'a': Failed reading: satisfy at 'b'"  #95 (line in Coconut source)
    assert ok(notChar("'"), "'") == "not '\\'': Failed reading: satisfy at \"'\""  #96 (line in Coconut source)
    assert (  #97 (line in Coconut source)
        ok(satisfyWith(ord, (_coconut_complex_partial(_coconut.operator.gt, {1: 96}, 2, ()))), "ab") == (97, "b")  #98 (line in Coconut source)
        and ok(satisfyWith(ord, (_coconut_complex_partial(_coconut.operator.gt, {1: 97}, 2, ()))), "a") == ": Failed reading: satisfyWith at 'a'")  #99 (line in Coconut source)
    assert ok(skip(isAlpha), "ab") == ((), "b") and ok(skip(isDigit), "ab") == ": Failed reading: skip at 'ab'"  #101 (line in Coconut source)
    assert (  #102 (line in Coconut source)
        ok(digit, "1") == ("1", "") and ok(space, " ") == (" ", "") and ok(anyChar, "") == ": not enough input at ''")  #103 (line in Coconut source)
    assert ok(peekChar, "ab") == (Just("a"), "ab") and ok(peekChar, "") == (nothing, "")  #105 (line in Coconut source)
    assert ok(peekChar_, "ab") == ("a", "ab") and ok(peekChar_, "") == ": not enough input at ''"  #106 (line in Coconut source)
    assert [c for c in "a-z_5F" if inClass("a-y0-9_")(c)] == ["a", "_", "5"]  #107 (line in Coconut source)
    assert [c for c in "a-z" if inClass("-a")(c)] == ["a", "-"] and [c for c in "a-z" if notInClass("z-")(c)] == ["a",]  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_characters)  #93 (line in Coconut source)


def test_strings() -> None:  #111 (line in Coconut source)
    assert ok(string("ab"), "abc") == ("ab", "c") and ok(string("ab"), "acb") == ": string at 'acb'"  #112 (line in Coconut source)
    assert (isinstance)(parse(string("ab"), "a"), Partial) and parse(string("ab"), "b") == Fail("b", [], "string")  #113 (line in Coconut source)
    assert ok(string("ab"), "a") == ": not enough input at 'a'" and ok(string(""), "a") == ("", "a")  #114 (line in Coconut source)
    assert (  #115 (line in Coconut source)
        ok(take(2), "abc") == ("ab", "c")  #116 (line in Coconut source)
        and ok(take(2), "a") == ": not enough input at 'a'"  #117 (line in Coconut source)
        and ok(take(-1), "a") == ("", "a"))  #118 (line in Coconut source)
    assert ok(takeWhile(isAlpha), "ab1") == ("ab", "1") and ok(takeWhile(isAlpha), "1") == ("", "1")  #120 (line in Coconut source)
    assert (  #121 (line in Coconut source)
        ok(takeWhile1(isAlpha), "ab") == ("ab", "")  #122 (line in Coconut source)
        and ok(takeWhile1(isAlpha), "1") == ": Failed reading: takeWhile1 at '1'")  #123 (line in Coconut source)
    assert ok(takeWhile1(isAlpha), "") == ": not enough input at ''"  #125 (line in Coconut source)
    assert ok(takeTill(isDigit), "ab1") == ("ab", "1") and ok(skipWhile(isAlpha), "ab1") == ((), "1")  #126 (line in Coconut source)
    assert ok(skipSpace, "  a") == ((), "a") and ok(takeText, "abc") == ("abc", "")  #127 (line in Coconut source)
    assert in_pieces(takeText, "abc") == Done("", "abc")  #128 (line in Coconut source)
    assert (  #129 (line in Coconut source)
        ok(endOfLine, "\r\nx") == ((), "x")  #130 (line in Coconut source)
        and ok(endOfLine, "\nx") == ((), "x")  #131 (line in Coconut source)
        and ok(many(endOfLine), "\r") == ([], "\r"))  #132 (line in Coconut source)
    assert isEndOfLine("\r") and not isEndOfLine(" ") and isHorizontalSpace("\t")  #134 (line in Coconut source)
    assert ok((_coconut_op_U3c_U2a_U2e)((_coconut_op_U2e_U2a_U3e)("(", decimal), ")"), "(12)") == (12, "")  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_strings)  #111 (line in Coconut source)


def test_case_insensitive_strings() -> None:  #138 (line in Coconut source)
    assert ok(asciiCI("Content-1"), "cONTENT-1x") == ("cONTENT-1", "x") and ok(asciiCI("É"), "É") == ("É", "")  #139 (line in Coconut source)
    assert (ok(asciiCI("ab"), "ac")).startswith("'B': ")  #140 (line in Coconut source)
    assert (  #141 (line in Coconut source)
        ok(stringCI("STRASSE"), "straße!") == ("straße", "!")  #142 (line in Coconut source)
        and ok(stringCI("ab"), "ac") == ": Failed reading: stringCI at 'ac'")  #143 (line in Coconut source)
    assert in_pieces(stringCI("ab"), "AB") == Done("", "AB")  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_case_insensitive_strings)  #138 (line in Coconut source)


def test_scanning() -> None:  #148 (line in Coconut source)
# up to the bracket that closes the first one
    @_coconut_tco  #150 (line in Coconut source)
    def depth(n: int, c: str) -> T.Any:  #150 (line in Coconut source)
        if n == 0:  #150 (line in Coconut source)
            return nothing  #150 (line in Coconut source)
        return _coconut_tail_call_of(Just)(n + {"(": 1, ")": -1}.get(c, 0))  #150 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(depth, None, lambda: {"int": lambda: int, "str": lambda: str, "T": lambda: T})  #150 (line in Coconut source)


    assert ok((_coconut_op_U2a_U3e)(char("("), runScanner(1, depth)), "((a)b)c") == (("(a)b)", 0), "c")  #152 (line in Coconut source)
    assert ok(scan(1, depth), "(a") == ("(a", "") and in_pieces(scan(1, depth), "(a))b") == Done("b", "(a))")  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_scanning)  #148 (line in Coconut source)


def test_choice() -> None:  #156 (line in Coconut source)
# a parser that fails goes back to where it started, however much it read
    p = (_coconut_op_U3c_U7c_U3e)(((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(string("for"), char(" ")), decimal)), ((_coconut_op_U3c_U24)(1, string("fortune"))))  #158 (line in Coconut source)
    assert ok(p, "for 12") == (12, "") and ok(p, "fortune") == (1, "") and in_pieces(p, "fortune") == Done("", 1)  #159 (line in Coconut source)
    assert ok(choice([string("a"), string("b")]), "b") == ("b", "") and (ok(choice([]), "b")).startswith(": ")  #160 (line in Coconut source)
    assert ok(option("x", string("a")), "b") == ("x", "b") and ok(eitherP(decimal, letter), "a") == (Right("a"), "")  #161 (line in Coconut source)
    assert ok((_coconut_op_U3c_U3e)(string("a"), string("b")), "b") == ("b", "") and ok((_coconut_op_U3c_U3e)(mempty, string("b")), "b") == ("b", "")  #162 (line in Coconut source)
    assert ok(try_(string("a")), "a") == ("a", "")  #163 (line in Coconut source)
# the error is the last one's
    assert ok((_coconut_op_U3c_U7c_U3e)(((_coconut_op_U3c_U3f_U3e)(char("a"), "x")), ((_coconut_op_U3c_U3f_U3e)(char("b"), "y"))), "c") == "y > 'b': Failed reading: satisfy at 'c'"  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_choice)  #156 (line in Coconut source)


def test_repeating() -> None:  #168 (line in Coconut source)
    assert ok(many(letter), "ab1") == (["a", "b"], "1") and (ok(some(letter), "1")).startswith("letter: ")  #169 (line in Coconut source)
    assert ok(many_(letter), "1") == ([], "1") and ok(many1(letter), "ab") == (["a", "b"], "")  #170 (line in Coconut source)
    assert ok(sepBy(decimal, char(",")), "1,2,3,") == ([1, 2, 3], ",") and ok(sepBy(decimal, char(",")), "x") == (  #171 (line in Coconut source)
        [], "x")  #172 (line in Coconut source)
    assert ok(sepBy1(decimal, char(",")), "1") == ([1,], "") and (ok(sepBy1(decimal, char(",")), "x")).startswith(  #174 (line in Coconut source)
        ": ")  #175 (line in Coconut source)
    comment = (_coconut_op_U2a_U3e)(string("<!--"), manyTill(anyChar, string("-->")))  #177 (line in Coconut source)
    assert ok(comment, "<!--a--b-->c") == (["a", "-", "-", "b"], "c")  #178 (line in Coconut source)
    assert ok(count(2, letter), "abc") == (["a", "b"], "c") and ok(count(0, letter), "abc") == ([], "abc")  #179 (line in Coconut source)
    assert ok(skipMany(letter), "ab1") == ((), "1") and (ok(skipMany1(letter), "1")).startswith("letter: ")  #180 (line in Coconut source)
# without using up the stack
    assert parseOnly(many(char("a")), "a" * 20000) == Right(["a",] * 20000)  #182 (line in Coconut source)
    assert parseOnly((_coconut_op_U2a_U3e)(skipMany(char("a")), endOfInput), "a" * 20000) == Right(())  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_repeating)  #168 (line in Coconut source)


def test_looking() -> None:  #186 (line in Coconut source)
    assert ok(match_(sepBy(decimal, char(","))), "1,02;") == (("1,02", [1, 2]), ";")  #187 (line in Coconut source)
    assert ok(AC.lookAhead(string("ab")), "abc") == ("ab", "abc")  #188 (line in Coconut source)
    assert in_pieces((_coconut_op_U3c_U2a)(match_(many(letter)), char(";")), "ab;") == Done("", ("ab", ["a", "b"]))  #189 (line in Coconut source)
    assert (ok(atEnd, ""), ok(atEnd, "a")) == ((True, ""), (False, "a"))  #190 (line in Coconut source)
    assert ok(endOfInput, "") == ((), "") and ok(endOfInput, "a") == ": endOfInput at 'a'"  #191 (line in Coconut source)
    assert (isinstance)(parse(endOfInput, ""), Partial) and feed(parse(endOfInput, ""), "a") == Fail(  #192 (line in Coconut source)
        "a", [], "endOfInput")  #193 (line in Coconut source)
    assert ok(AC.satisfyElem(isAlpha), "ab") == ("a", "b")  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_looking)  #186 (line in Coconut source)


def test_numbers() -> None:  #198 (line in Coconut source)
    assert ok(decimal, "012a") == (12, "a") and ok(hexadecimal, "fFg") == (255, "g")  #199 (line in Coconut source)
    assert [ok(signed(decimal), s)[0] for s in ("-1", "+2", "3")] == [-1, 2, 3]  #200 (line in Coconut source)
    cases = [  #201 (line in Coconut source)
        ("1", 1, ""), ("-1.5", -1.5, ""), ("+12e2x", 1200, "x"), ("1.", 1, ""), ("1.5e", 1.5, "e"), ("1e-2", 0.01, ""), ("2E+1", 20, "")]  #202 (line in Coconut source)
    assert [ok(double, s) for s, _, _ in cases] == [(x, rest) for _, x, rest in cases]  #204 (line in Coconut source)
    assert [in_pieces(double, s) for s, _, _ in cases] == [Done(rest, x) for _, x, rest in cases]  #205 (line in Coconut source)
    assert ok(double, ".5") == ": Failed reading: takeWhile1 at '.5'" and ok(double, "-") == ": not enough input at ''"  #206 (line in Coconut source)
    assert ok(scientific, "1.25e1000000000") == (Scientific(125, 999999998), "") and ok(double, "1e400") == (  #207 (line in Coconut source)
        float("inf"), "")  #208 (line in Coconut source)
    assert ok(rational, "0.1") == (Fraction(1, 10), "")  #210 (line in Coconut source)
    numbers = [ok(number, s)[0] for s in ("120", "1.5", "1e2", "10e-1")]  #211 (line in Coconut source)
    assert numbers == [120, 1.5, 100, 1.0] and [type(n) for n in numbers] == [int, float, int, float]  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_numbers)  #198 (line in Coconut source)


def test_word8s() -> None:  #215 (line in Coconut source)
    @do  #216 (line in Coconut source)
    async def packet() -> W.Parser[(_coconut.typing.Tuple[int, bytes])]:  #217 (line in Coconut source)
        kind = await W.anyWord8  #218 (line in Coconut source)
        size = await W.anyWord8  #219 (line in Coconut source)
        return W.take(size).__fmap__(lambda payload: (kind, payload))  #220 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(packet, None, lambda: {"W": lambda: W, "_coconut": lambda: _coconut, "int": lambda: int, "bytes": lambda: bytes})  #216 (line in Coconut source)


    assert W.parseOnly(packet(), b"\x01\x03abcd") == Right((1, b"abc"))  #222 (line in Coconut source)
    assert in_pieces(packet(), b"\x01\x03abc") == Done(b"", (1, b"abc"))  #223 (line in Coconut source)
    assert W.parseOnly(W.word8(1), b"\x02") == Left("1: Failed reading: satisfy")  #224 (line in Coconut source)
    assert W.parseOnly(W.notWord8(1), b"\x01") == Left("not 1: Failed reading: satisfy")  #225 (line in Coconut source)
    assert W.parse(W.peekWord8, b"a") == Done(b"a", Just(97)) and W.parse(W.peekWord8_, b"a") == Done(b"a", 97)  #226 (line in Coconut source)
    assert W.parse(W.takeWhile(W.inClass("a-c")), b"abcd") == Done(b"d", b"abc") and W.notInClass("a")(98)  #227 (line in Coconut source)
    assert W.parse(W.takeWhileIncluding((_coconut_complex_partial(_coconut.operator.ne, {1: 0}, 2, ()))), b"ab\x00c") == Done(b"c", b"ab\x00")  #228 (line in Coconut source)
    assert in_pieces(W.takeWhileIncluding((_coconut_complex_partial(_coconut.operator.ne, {1: 0}, 2, ()))), b"ab\x00c") == Done(b"c", b"ab\x00")  #229 (line in Coconut source)
    assert W.parseOnly(W.takeWhileIncluding((_coconut_complex_partial(_coconut.operator.ne, {1: 0}, 2, ()))), b"ab") == Left(  #230 (line in Coconut source)
        "Failed reading: takeWhileIncluding reached end of input")  #231 (line in Coconut source)
    assert W.parse(W.getChunk, b"ab") == Done(b"ab", Just(b"ab")) and W.parseOnly(W.getChunk, b"") == Right(nothing)  #233 (line in Coconut source)
    assert W.parseOnly(W.runScanner(0, lambda n, w: Just(n + w) if n < 200 else nothing), b"abcd") == Right((b"abc", 294))  #234 (line in Coconut source)
    assert W.parseOnly((_coconut_op_U2a_U3e)(W.string(b"ab"), W.takeByteString), b"abcd") == Right(b"cd")  #235 (line in Coconut source)
    assert W.parseOnly((_coconut_op_U3c_U2a)((_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(W.skip((_coconut_complex_partial(_coconut.operator.eq, {1: 97}, 2, ()))), W.takeTill((_coconut_complex_partial(_coconut.operator.eq, {1: 99}, 2, ())))), W.skipWhile((_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ())))), W.endOfInput), b"abcd") == Right(  #236 (line in Coconut source)
        b"b")  #237 (line in Coconut source)
    assert (  #239 (line in Coconut source)
        W.parseOnly(W.satisfyWith(chr, isAlpha), b"a") == Right("a")  #240 (line in Coconut source)
        and W.parseOnly(W.takeWhile1((_coconut_complex_partial(_coconut.operator.gt, {1: 99}, 2, ()))), b"dea") == Right(b"de"))  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_word8s)  #215 (line in Coconut source)


def test_char8() -> None:  #245 (line in Coconut source)
    @do  #246 (line in Coconut source)
    async def header() -> C.Parser[(_coconut.typing.Tuple[bytes, bytes])]:  #247 (line in Coconut source)
        name = await C.takeWhile1(C.notInClass(":\r\n"))  #248 (line in Coconut source)
        await C.char(":")  #249 (line in Coconut source)
        await C.skipSpace  #250 (line in Coconut source)
        value = await C.takeTill(lambda c: c in "\r\n")  #251 (line in Coconut source)
        return C.endOfLine.__fmap__(const((name, value)))  #252 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(header, None, lambda: {"C": lambda: C, "_coconut": lambda: _coconut, "bytes": lambda: bytes})  #246 (line in Coconut source)


    headers = (_coconut_op_U3c_U2a)(C.many_(header()), C.endOfLine)  #254 (line in Coconut source)
    text = b"Host: example.com\r\nAccept: */*\r\n\r\n"  #255 (line in Coconut source)
    expected = [(b"Host", b"example.com"), (b"Accept", b"*/*")]  #256 (line in Coconut source)
    assert C.parse(headers, text) == Done(b"", expected)  #257 (line in Coconut source)
    assert [in_pieces(headers, text, n) for n in (1, 2, 5)] == [Done(b"", expected),] * 3  #258 (line in Coconut source)
    assert C.parse(C.char("a"), b"ab") == Done(b"b", "a") and C.parse(C.char8("a"), b"ab") == Done(b"b", 97)  #259 (line in Coconut source)
    assert C.parseOnly(C.notChar("a"), b"a") == Left("not a: Failed reading: satisfy")  #260 (line in Coconut source)
    assert C.parse(C.peekChar, b"a") == Done(b"a", Just("a")) and C.parse(C.peekChar_, b"a") == Done(b"a", "a")  #261 (line in Coconut source)
    assert C.parseOnly(C.stringCI(b"HTTP"), b"http") == Right(b"http") and in_pieces(C.stringCI(b"ab"), b"AB") == Done(  #262 (line in Coconut source)
        b"", b"AB")  #263 (line in Coconut source)
    assert [C.parseOnly(p, b"-12.5e1") for p in (C.double, C.scientific, C.rational, C.number)] == [Right(-125),] * 4  #265 (line in Coconut source)
    assert in_pieces(C.double, b"1.5e1") == Done(b"", 15.0)  #266 (line in Coconut source)
    assert C.parseOnly(C.signed(C.decimal), b"-12") == Right(-12) and C.parseOnly(C.hexadecimal, b"fF") == Right(255)  #267 (line in Coconut source)
    assert C.parseOnly(C.scan(0, lambda n, c: Just(n + 1) if n < 2 and c.isalpha() else nothing), b"abc") == Right(b"ab")  #268 (line in Coconut source)
    letters = [chr(n) for n in range(256) if C.isAlpha_iso8859_15(chr(n)) and not C.isAlpha_ascii(chr(n))]  #269 (line in Coconut source)
# (in ISO-8859-15, these are letters that aren't at the same place in Unicode)
    assert [c for c in letters if not c.isalpha()] == ["\xa6", "\xa8", "\xb4", "\xb8", "\xbc", "\xbd", "\xbe"]  #271 (line in Coconut source)
    assert C.isSpace("\v") and not C.isSpace("\xa0") and C.isSpace_w8(32) and C.isDigit_w8(48)  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_char8)  #245 (line in Coconut source)


def test_lazy() -> None:  #275 (line in Coconut source)
    pieces = iter(["1,2", "", "3", ",4 ", "5", "6"])  #276 (line in Coconut source)
    result: T.Any = L.parse(sepBy(decimal, char(",")), pieces)  #277 (line in Coconut source)
# (the pieces that it doesn't need are still there)
    assert result.x == [1, 23, 4] and next(pieces) == "5"  #279 (line in Coconut source)
    assert list(result.rest) == [" ", "6"]  #280 (line in Coconut source)
    assert L.parseOnly(takeText, ["ab", "c"]) == Right("abc") and L.parseOnly(takeText, []) == Right("")  #281 (line in Coconut source)
    assert L.parse(decimal, "12") == Done("", 12) and L.parseOnly(char("a"), ["b",]) == Left(  #282 (line in Coconut source)
        "'a': Failed reading: satisfy")  #283 (line in Coconut source)
    assert (  #285 (line in Coconut source)
        WL.parseOnly(WL.takeByteString, [b"ab", b"c"]) == Right(b"abc")  #286 (line in Coconut source)
        and WL.parseOnly(WL.takeByteString, []) == Right(b""))  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lazy)  #275 (line in Coconut source)


def test_many_pieces() -> None:  #291 (line in Coconut source)
    piece = b"x" * 1000  #292 (line in Coconut source)
    assert WL.parseOnly((_coconut_op_U3c_U2a)(WL.take(10000000), WL.endOfInput), [piece,] * 10000) == Right(piece * 10000)  #293 (line in Coconut source)
    assert WL.parseOnly(WL.takeByteString, [piece,] * 10000) == Right(piece * 10000)  #294 (line in Coconut source)
# a Partial can be given different input more than once
    partial = feed(parse(take(3), "a"), "b")  #296 (line in Coconut source)
    assert [feed(partial, s) for s in ("cd", "e", "")] == [  #297 (line in Coconut source)
        Done("d", "abc"), Done("", "abe"), Fail("ab", [], "not enough input")]  #298 (line in Coconut source)
    assert in_pieces((_coconut_op_U2a_U3e)(char("a"), match_(take(3))), "abcde") == Done("e", ("bcd", "bcd"))  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_many_pieces)  #291 (line in Coconut source)


def test_types() -> None:  #303 (line in Coconut source)
    assert [Types.chunkElemToChar(x) for x in ("a", 97)] == ["a", "a"] and (isinstance)(setting(), Types.Parser)  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_types)  #303 (line in Coconut source)


def test_pieces_make_no_difference() -> None:  #307 (line in Coconut source)
# (from QC.Rechunked: how the input is divided up doesn't change the result)
    parsers = [  #309 (line in Coconut source)
        takeWhile(isAlpha),  #310 (line in Coconut source)
        takeWhile1(isDigit),  #311 (line in Coconut source)
        string("ab"),  #312 (line in Coconut source)
        stringCI("aB"),  #313 (line in Coconut source)
        many(letter),  #314 (line in Coconut source)
        double,  #315 (line in Coconut source)
        sepBy(decimal, char(",")),  #316 (line in Coconut source)
        takeTill(isSpace),  #317 (line in Coconut source)
        endOfInput,  #318 (line in Coconut source)
        match_(many((_coconut_op_U3c_U7c_U3e)(string("a"), string("bb")))),  #319 (line in Coconut source)
        scan(3, lambda n, _: Just(n - 1) if n else nothing),  #320 (line in Coconut source)
        peekChar, atEnd, (_coconut_op_U2a_U3e)(AC.lookAhead(take(2)), take(1)), (_coconut_op_U3c_U7c_U3e)(asciiCI("ab"), takeText)]  #321 (line in Coconut source)

    @_coconut_tco  #324 (line in Coconut source)
    def same(chars: T.List[int], size: int) -> bool:  #324 (line in Coconut source)
        _coconut_where_s_0 = "".join(("aAbB1.,e- "[n % 10] for n in chars))  #326 (line in Coconut source)

        return _coconut_tail_call_of(all)((in_pieces(p, _coconut_where_s_0, abs(size) + 1) == feed(parse(p, _coconut_where_s_0), "") for p in parsers))  #325 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(same, None, lambda: {"T": lambda: T, "int": lambda: int, "bool": lambda: bool})  #324 (line in Coconut source)


    assert isSuccess(unIO(quickCheckResult(same)))  #328 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pieces_make_no_difference)  #307 (line in Coconut source)
