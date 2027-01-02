#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd1a4302b

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_attoparsec.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Data.Attoparsec, many of them from the attoparsec package's own test suite."""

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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)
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
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Data.Attoparsec.Text")  # NOQA (every name)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.Text import *  # NOQA (every name)  #14 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (every name)  #14 (line in Coconut source)
from prelude.Data.Attoparsec.Text import _coconut_op_U3c_U3f_U3e  #15 (line in Coconut source)
from prelude.Data.Attoparsec.Text import _coconut_op_U2e_U2a_U3e  #15 (line in Coconut source)
from prelude.Data.Attoparsec.Text import _coconut_op_U3c_U2a_U2e  #15 (line in Coconut source)
import prelude.Data.Attoparsec.ByteString as W  #16 (line in Coconut source)
import prelude.Data.Attoparsec.ByteString.Char8 as C  #17 (line in Coconut source)
import prelude.Data.Attoparsec.ByteString.Lazy as WL  #18 (line in Coconut source)
import prelude.Data.Attoparsec.Combinator as AC  #19 (line in Coconut source)
import prelude.Data.Attoparsec.Text.Lazy as L  #20 (line in Coconut source)
import prelude.Data.Attoparsec.Types as Types  #21 (line in Coconut source)


def test_recursive_grammar():  #24 (line in Coconut source)
    nested: T.Any = lazy(lambda: (_coconut_op_U3c_U7c_U3e)(  #25 (line in Coconut source)
        decimal, ((_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(char("["), sepBy(nested, char(","))), char("]")))))  #26 (line in Coconut source)
    assert parseOnly(nested, "[1,[2,3],[]]") == Right([1, [2, 3], []])  #28 (line in Coconut source)
    deep = 3000  #29 (line in Coconut source)
    assert (isinstance)(parseOnly(nested, "[" * deep + "]" * deep), Right)  #30 (line in Coconut source)
    in_bytes: T.Any = W.lazy(lambda: (_coconut_op_U3c_U7c_U3e)(  #31 (line in Coconut source)
        C.decimal, ((_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(W.string(b"["), W.many_(in_bytes)), W.string(b"]")))))  #32 (line in Coconut source)
    assert W.parseOnly(in_bytes, b"[[1]]") == Right([[1,],])  #34 (line in Coconut source)



@do  #37 (line in Coconut source)
@_coconut_lazy_annotated  #38 (line in Coconut source)
async def setting() -> Parser[(_coconut.typing.Tuple[str, int])]:  #38 (line in Coconut source)
    name = await takeWhile1(isAlpha)  #39 (line in Coconut source)
    await skipSpace  #40 (line in Coconut source)
    await char("=")  #41 (line in Coconut source)
    await skipSpace  #42 (line in Coconut source)
    return decimal.__fmap__(lambda n: (name, n))  #43 (line in Coconut source)



def ok(p: T.Any, s: str) -> T.Any:  #46 (line in Coconut source)
    """The result and the rest of the input of a parser that's given all of its input."""  #47 (line in Coconut source)
    _coconut_case_match_to_0 = feed(parse(p, s), "")  #48 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #49 (line in Coconut source)
    if TYPE_CHECKING:  #49 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #49 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut.unmatched  #49 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #49 (line in Coconut source)
        rest = _coconut.unmatched  #49 (line in Coconut source)
        x = _coconut.unmatched  #49 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Done if TYPE_CHECKING or _coconut_type(Done) is _coconut_type else _coconut_checkable(Done)):  #49 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Done, 'Done', 2)  # type: _coconut_matched_fields  #49 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #49 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_0[0]  #49 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[1]  #49 (line in Coconut source)
            _coconut_case_match_check_0 = True  #49 (line in Coconut source)
    if _coconut_case_match_check_0:  #49 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #49 (line in Coconut source)
        x = _coconut_match_set_name_x  #49 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #49 (line in Coconut source)
        return (x, rest)  #49 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #50 (line in Coconut source)
        if TYPE_CHECKING:  #50 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #50 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Partial if TYPE_CHECKING or _coconut_type(Partial) is _coconut_type else _coconut_checkable(Partial)):  #50 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Partial, 'Partial', 1)  # type: _coconut_matched_fields  #50 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #50 (line in Coconut source)
                _coconut_case_match_check_0 = True  #50 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #50 (line in Coconut source)
            return "Partial"  #50 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #51 (line in Coconut source)
        if TYPE_CHECKING:  #51 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #51 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut.unmatched  #51 (line in Coconut source)
            _coconut_match_set_name_contexts = _coconut.unmatched  #51 (line in Coconut source)
            _coconut_match_set_name_msg = _coconut.unmatched  #51 (line in Coconut source)
            rest = _coconut.unmatched  #51 (line in Coconut source)
            contexts = _coconut.unmatched  #51 (line in Coconut source)
            msg = _coconut.unmatched  #51 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Fail if TYPE_CHECKING or _coconut_type(Fail) is _coconut_type else _coconut_checkable(Fail)):  #51 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Fail, 'Fail', 3)  # type: _coconut_matched_fields  #51 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #51 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_2[0]  #51 (line in Coconut source)
                _coconut_match_set_name_contexts = _coconut_match_temp_2[1]  #51 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_2[2]  #51 (line in Coconut source)
                _coconut_case_match_check_0 = True  #51 (line in Coconut source)
        if _coconut_case_match_check_0:  #51 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #51 (line in Coconut source)
            contexts = _coconut_match_set_name_contexts  #51 (line in Coconut source)
            msg = _coconut_match_set_name_msg  #51 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #51 (line in Coconut source)
            return f"{' > '.join(contexts)}: {msg} at {rest!r}"  #51 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #48 (line in Coconut source)
        if TYPE_CHECKING:  #48 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #48 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Done, 2)[0] or Done) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Partial, 1)[0] or Partial) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Fail, 3)[0] or Fail):  #48 (line in Coconut source)
                _coconut.match_already_handled()  #48 (line in Coconut source)
            else:  #48 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #48 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #48 (line in Coconut source)

    raise _coconut_MatchError('match feed(parse(p, s), ""):', _coconut_case_match_to_0)  #48 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(ok)  #46 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def in_pieces(p: T.Any, s: _coconut.typing.Union[str, bytes], size: int=1) -> T.Any:  #54 (line in Coconut source)
    """The result of a parser that's given its input a few characters at a time."""  #55 (line in Coconut source)
    return _coconut_tail_call_of(feed)(  #56 (line in Coconut source)
        reduce(  #57 (line in Coconut source)
            feed,  #58 (line in Coconut source)
            [s[i:i + size] for i in range(size, len(s), size)],  #59 (line in Coconut source)
            parse(p, s[:size])),  #60 (line in Coconut source)
        s[:0])  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(in_pieces)  #54 (line in Coconut source)


def test_running() -> None:  #66 (line in Coconut source)
    assert parseOnly(setting(), "width = 80") == Right(("width", 80))  #67 (line in Coconut source)
    assert parse(setting(), "width = 80;") == Done(";", ("width", 80))  #68 (line in Coconut source)
    assert (isinstance)(parse(setting(), "width = 80"), Partial)  #69 (line in Coconut source)
    assert feed(feed(feed(parse(setting(), "wid"), "th=8"), "0"), "") == Done(  #70 (line in Coconut source)
        "", ("width", 80))  #71 (line in Coconut source)
    assert in_pieces(setting(), "width = 80") == Done("", ("width", 80))  #73 (line in Coconut source)
    assert parseOnly(setting(), "width 80") == Left("'=': Failed reading: satisfy")  #74 (line in Coconut source)
    assert parseOnly(setting(), "width") == Left("'=': not enough input")  #75 (line in Coconut source)
    # more input goes on the end of what's left
    assert (  #77 (line in Coconut source)
        feed(Done("a", 1), "b") == Done("ab", 1)  #78 (line in Coconut source)
        and feed(Fail("a", [], "x"), "b") == Fail("ab", [], "x"))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_running)  #66 (line in Coconut source)


def test_results() -> None:  #83 (line in Coconut source)
    partial = parse(decimal, "1")  #84 (line in Coconut source)
    assert (maybeResult(Done("", 1)), maybeResult(partial), maybeResult(Fail("", [], "x"))) == (  #85 (line in Coconut source)
        Just(1), nothing, nothing)  #86 (line in Coconut source)
    assert (eitherResult(partial), eitherResult(Fail("", ["a", "b"], "x"))) == (  #88 (line in Coconut source)
        Left("Result: incomplete input"), Left("a > b: x"))  #89 (line in Coconut source)
    assert (  #91 (line in Coconut source)
        show(Done("a", Just(1))) == 'Done "a" (Just 1)'  #92 (line in Coconut source)
        and show(Fail("a", ["b",], "c")) == 'Fail "a" ["b"] "c"')  #93 (line in Coconut source)
    assert show(Just(partial)) == "Just (Partial _)"  #95 (line in Coconut source)
    assert (feed)(fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), partial), "2 ") == Done(" ", 13) and fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), Fail("", [], "x")) == Fail(  #96 (line in Coconut source)
        "", [], "x")  #97 (line in Coconut source)
    assert (  #99 (line in Coconut source)
        compareResults(partial, partial) == nothing  #100 (line in Coconut source)
        and compareResults(Done("", 1), Done("", 1)) == Just(True))  #101 (line in Coconut source)
    assert compareResults(partial, Done("", 1)) == Just(False)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_results)  #83 (line in Coconut source)


def test_parse_with(capsys: T.Any) -> None:  #106 (line in Coconut source)
    pieces = iter(["th = ", "8", "0", "", "unused"])  #107 (line in Coconut source)
    assert unIO(parseWith(IO(lambda: next(pieces)), setting(), "wid")) == Done(  #108 (line in Coconut source)
        "", ("width", 80))  #109 (line in Coconut source)
    assert next(pieces) == "unused"  #111 (line in Coconut source)
    assert parseWith(Just("1 "), decimal, "1") == Just(Done(" ", 11))  #112 (line in Coconut source)
    unIO(parseTest(decimal, "12 "))  #113 (line in Coconut source)
    assert capsys.readouterr().out == 'Done " " 12\n'  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parse_with)  #106 (line in Coconut source)


def test_characters() -> None:  #117 (line in Coconut source)
    assert ([  #118 (line in Coconut source)
            ok(p, "ab")  #120 (line in Coconut source)
            for p in (char("a"), notChar("b"), anyChar, satisfy(isAlpha), letter)]  #121 (line in Coconut source)
        == [("a", "b"),] * 5)  #123 (line in Coconut source)
    assert ok(char("a"), "b") == "'a': Failed reading: satisfy at 'b'"  #125 (line in Coconut source)
    assert ok(notChar("'"), "'") == "not '\\'': Failed reading: satisfy at \"'\""  #126 (line in Coconut source)
    assert (  #127 (line in Coconut source)
        ok(satisfyWith(ord, (_coconut_complex_partial(_coconut.operator.gt, {1: 96}, 2, ()))), "ab") == (97, "b")  #128 (line in Coconut source)
        and ok(satisfyWith(ord, (_coconut_complex_partial(_coconut.operator.gt, {1: 97}, 2, ()))), "a") == ": Failed reading: satisfyWith at 'a'")  #129 (line in Coconut source)
    assert (  #131 (line in Coconut source)
        ok(skip(isAlpha), "ab") == ((), "b")  #132 (line in Coconut source)
        and ok(skip(isDigit), "ab") == ": Failed reading: skip at 'ab'")  #133 (line in Coconut source)
    assert (  #135 (line in Coconut source)
        ok(digit, "1") == ("1", "")  #136 (line in Coconut source)
        and ok(space, " ") == (" ", "")  #137 (line in Coconut source)
        and ok(anyChar, "") == ": not enough input at ''")  #138 (line in Coconut source)
    assert ok(peekChar, "ab") == (Just("a"), "ab") and ok(peekChar, "") == (nothing, "")  #140 (line in Coconut source)
    assert (  #141 (line in Coconut source)
        ok(peekChar_, "ab") == ("a", "ab")  #142 (line in Coconut source)
        and ok(peekChar_, "") == ": not enough input at ''")  #143 (line in Coconut source)
    assert [c for c in "a-z_5F" if inClass("a-y0-9_")(c)] == ["a", "_", "5"]  #145 (line in Coconut source)
    assert (  #146 (line in Coconut source)
        [c for c in "a-z" if inClass("-a")(c)] == ["a", "-"]  #147 (line in Coconut source)
        and [c for c in "a-z" if notInClass("z-")(c)] == ["a",])  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_characters)  #117 (line in Coconut source)


def test_strings() -> None:  #152 (line in Coconut source)
    assert (  #153 (line in Coconut source)
        ok(string("ab"), "abc") == ("ab", "c")  #154 (line in Coconut source)
        and ok(string("ab"), "acb") == ": string at 'acb'")  #155 (line in Coconut source)
    assert (  #157 (line in Coconut source)
        (isinstance)(parse(string("ab"), "a"), Partial)  #158 (line in Coconut source)
        and parse(string("ab"), "b") == Fail("b", [], "string"))  #159 (line in Coconut source)
    assert (  #161 (line in Coconut source)
        ok(string("ab"), "a") == ": not enough input at 'a'"  #162 (line in Coconut source)
        and ok(string(""), "a") == ("", "a"))  #163 (line in Coconut source)
    assert (  #165 (line in Coconut source)
        ok(take(2), "abc") == ("ab", "c")  #166 (line in Coconut source)
        and ok(take(2), "a") == ": not enough input at 'a'"  #167 (line in Coconut source)
        and ok(take(-1), "a") == ("", "a"))  #168 (line in Coconut source)
    assert (  #170 (line in Coconut source)
        ok(takeWhile(isAlpha), "ab1") == ("ab", "1")  #171 (line in Coconut source)
        and ok(takeWhile(isAlpha), "1") == ("", "1"))  #172 (line in Coconut source)
    assert (  #174 (line in Coconut source)
        ok(takeWhile1(isAlpha), "ab") == ("ab", "")  #175 (line in Coconut source)
        and ok(takeWhile1(isAlpha), "1") == ": Failed reading: takeWhile1 at '1'")  #176 (line in Coconut source)
    assert ok(takeWhile1(isAlpha), "") == ": not enough input at ''"  #178 (line in Coconut source)
    assert (  #179 (line in Coconut source)
        ok(takeTill(isDigit), "ab1") == ("ab", "1")  #180 (line in Coconut source)
        and ok(skipWhile(isAlpha), "ab1") == ((), "1"))  #181 (line in Coconut source)
    assert ok(skipSpace, "  a") == ((), "a") and ok(takeText, "abc") == ("abc", "")  #183 (line in Coconut source)
    assert in_pieces(takeText, "abc") == Done("", "abc")  #184 (line in Coconut source)
    assert (  #185 (line in Coconut source)
        ok(endOfLine, "\r\nx") == ((), "x")  #186 (line in Coconut source)
        and ok(endOfLine, "\nx") == ((), "x")  #187 (line in Coconut source)
        and ok(many(endOfLine), "\r") == ([], "\r"))  #188 (line in Coconut source)
    assert isEndOfLine("\r") and not isEndOfLine(" ") and isHorizontalSpace("\t")  #190 (line in Coconut source)
    assert ok((_coconut_op_U3c_U2a_U2e)((_coconut_op_U2e_U2a_U3e)("(", decimal), ")"), "(12)") == (12, "")  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_strings)  #152 (line in Coconut source)


def test_case_insensitive_strings() -> None:  #194 (line in Coconut source)
    assert (  #195 (line in Coconut source)
        ok(asciiCI("Content-1"), "cONTENT-1x") == ("cONTENT-1", "x")  #196 (line in Coconut source)
        and ok(asciiCI("É"), "É") == ("É", ""))  #197 (line in Coconut source)
    assert (ok(asciiCI("ab"), "ac")).startswith("'B': ")  #199 (line in Coconut source)
    assert (  #200 (line in Coconut source)
        ok(stringCI("STRASSE"), "straße!") == ("straße", "!")  #201 (line in Coconut source)
        and ok(stringCI("ab"), "ac") == ": Failed reading: stringCI at 'ac'")  #202 (line in Coconut source)
    assert in_pieces(stringCI("ab"), "AB") == Done("", "AB")  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_case_insensitive_strings)  #194 (line in Coconut source)


def test_scanning() -> None:  #207 (line in Coconut source)
    # up to the bracket that closes the first one
    @_coconut_tco  #209 (line in Coconut source)
    def depth(n: int, c: str) -> T.Any:  #209 (line in Coconut source)
        if n == 0:  #210 (line in Coconut source)
            return nothing  #210 (line in Coconut source)
        return _coconut_tail_call_of(Just)(n + {"(": 1, ")": -1}.get(c, 0))  #210 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(depth, None, lambda: {"int": lambda: int, "str": lambda: str, "T": lambda: T})  #209 (line in Coconut source)


    assert ok((_coconut_op_U2a_U3e)(char("("), runScanner(1, depth)), "((a)b)c") == (("(a)b)", 0), "c")  #213 (line in Coconut source)
    assert (  #214 (line in Coconut source)
        ok(scan(1, depth), "(a") == ("(a", "")  #215 (line in Coconut source)
        and in_pieces(scan(1, depth), "(a))b") == Done("b", "(a))"))  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_scanning)  #207 (line in Coconut source)


def test_choice() -> None:  #220 (line in Coconut source)
    # a parser that fails goes back to where it started, however much it read
    p = (_coconut_op_U3c_U7c_U3e)(((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(string("for"), char(" ")), decimal)), ((_coconut_op_U3c_U24)(1, string("fortune"))))  #222 (line in Coconut source)
    assert (  #223 (line in Coconut source)
        ok(p, "for 12") == (12, "")  #224 (line in Coconut source)
        and ok(p, "fortune") == (1, "")  #225 (line in Coconut source)
        and in_pieces(p, "fortune") == Done("", 1))  #226 (line in Coconut source)
    assert (  #228 (line in Coconut source)
        ok(choice([string("a"), string("b")]), "b") == ("b", "")  #229 (line in Coconut source)
        and (ok(choice([]), "b")).startswith(": "))  #230 (line in Coconut source)
    assert (  #232 (line in Coconut source)
        ok(option("x", string("a")), "b") == ("x", "b")  #233 (line in Coconut source)
        and ok(eitherP(decimal, letter), "a") == (Right("a"), ""))  #234 (line in Coconut source)
    assert (  #236 (line in Coconut source)
        ok((_coconut_op_U3c_U3e)(string("a"), string("b")), "b") == ("b", "")  #237 (line in Coconut source)
        and ok((_coconut_op_U3c_U3e)(mempty, string("b")), "b") == ("b", ""))  #238 (line in Coconut source)
    assert ok(try_(string("a")), "a") == ("a", "")  #240 (line in Coconut source)
    # the error is the last one's
    assert (  #242 (line in Coconut source)
        ok((_coconut_op_U3c_U7c_U3e)(((_coconut_op_U3c_U3f_U3e)(char("a"), "x")), ((_coconut_op_U3c_U3f_U3e)(char("b"), "y"))), "c")  #243 (line in Coconut source)
        == "y > 'b': Failed reading: satisfy at 'c'")  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_choice)  #220 (line in Coconut source)


def test_repeating() -> None:  #248 (line in Coconut source)
    assert (  #249 (line in Coconut source)
        ok(many(letter), "ab1") == (["a", "b"], "1")  #250 (line in Coconut source)
        and (ok(some(letter), "1")).startswith("letter: "))  #251 (line in Coconut source)
    assert ok(many_(letter), "1") == ([], "1") and ok(many1(letter), "ab") == (  #253 (line in Coconut source)
        ["a", "b"], "")  #254 (line in Coconut source)
    assert ok(sepBy(decimal, char(",")), "1,2,3,") == ([1, 2, 3], ",") and ok(sepBy(decimal, char(",")), "x") == (  #256 (line in Coconut source)
        [], "x")  #257 (line in Coconut source)
    assert ok(sepBy1(decimal, char(",")), "1") == ([1,], "") and (ok(sepBy1(decimal, char(",")), "x")).startswith(  #259 (line in Coconut source)
        ": ")  #260 (line in Coconut source)
    comment = (_coconut_op_U2a_U3e)(string("<!--"), manyTill(anyChar, string("-->")))  #262 (line in Coconut source)
    assert ok(comment, "<!--a--b-->c") == (["a", "-", "-", "b"], "c")  #263 (line in Coconut source)
    assert (  #264 (line in Coconut source)
        ok(count(2, letter), "abc") == (["a", "b"], "c")  #265 (line in Coconut source)
        and ok(count(0, letter), "abc") == ([], "abc"))  #266 (line in Coconut source)
    assert (  #268 (line in Coconut source)
        ok(skipMany(letter), "ab1") == ((), "1")  #269 (line in Coconut source)
        and (ok(skipMany1(letter), "1")).startswith("letter: "))  #270 (line in Coconut source)
    # without using up the stack
    assert parseOnly(many(char("a")), "a" * 20000) == Right(["a",] * 20000)  #273 (line in Coconut source)
    assert parseOnly((_coconut_op_U2a_U3e)(skipMany(char("a")), endOfInput), "a" * 20000) == Right(())  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_repeating)  #248 (line in Coconut source)


def test_looking() -> None:  #277 (line in Coconut source)
    assert ok(match_(sepBy(decimal, char(","))), "1,02;") == (("1,02", [1, 2]), ";")  #278 (line in Coconut source)
    assert ok(AC.lookAhead(string("ab")), "abc") == ("ab", "abc")  #279 (line in Coconut source)
    assert in_pieces((_coconut_op_U3c_U2a)(match_(many(letter)), char(";")), "ab;") == Done(  #280 (line in Coconut source)
        "", ("ab", ["a", "b"]))  #281 (line in Coconut source)
    assert (ok(atEnd, ""), ok(atEnd, "a")) == ((True, ""), (False, "a"))  #283 (line in Coconut source)
    assert (  #284 (line in Coconut source)
        ok(endOfInput, "") == ((), "") and ok(endOfInput, "a") == ": endOfInput at 'a'")  #285 (line in Coconut source)
    assert (isinstance)(parse(endOfInput, ""), Partial) and feed(parse(endOfInput, ""), "a") == Fail(  #287 (line in Coconut source)
        "a", [], "endOfInput")  #288 (line in Coconut source)
    assert ok(AC.satisfyElem(isAlpha), "ab") == ("a", "b")  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_looking)  #277 (line in Coconut source)


def test_numbers() -> None:  #293 (line in Coconut source)
    assert ok(decimal, "012a") == (12, "a") and ok(hexadecimal, "fFg") == (255, "g")  #294 (line in Coconut source)
    assert [ok(signed(decimal), s)[0] for s in ("-1", "+2", "3")] == [-1, 2, 3]  #295 (line in Coconut source)
    cases = [  #296 (line in Coconut source)
        ("1", 1, ""),  #297 (line in Coconut source)
        ("-1.5", -1.5, ""),  #298 (line in Coconut source)
        ("+12e2x", 1200, "x"),  #299 (line in Coconut source)
        ("1.", 1, ""),  #300 (line in Coconut source)
        ("1.5e", 1.5, "e"),  #301 (line in Coconut source)
        ("1e-2", 0.01, ""),  #302 (line in Coconut source)
        ("2E+1", 20, "")]  #303 (line in Coconut source)
    assert [ok(double, s) for s, _, _ in cases] == [(x, rest) for _, x, rest in cases]  #305 (line in Coconut source)
    assert [in_pieces(double, s) for s, _, _ in cases] == [  #306 (line in Coconut source)
        Done(rest, x) for _, x, rest in cases]  #307 (line in Coconut source)
    assert (  #309 (line in Coconut source)
        ok(double, ".5") == ": Failed reading: takeWhile1 at '.5'"  #310 (line in Coconut source)
        and ok(double, "-") == ": not enough input at ''")  #311 (line in Coconut source)
    assert ok(scientific, "1.25e1000000000") == (Scientific(125, 999999998), "") and ok(double, "1e400") == (  #313 (line in Coconut source)
        float("inf"), "")  #314 (line in Coconut source)
    assert ok(rational, "0.1") == (Fraction(1, 10), "")  #316 (line in Coconut source)
    numbers = [ok(number, s)[0] for s in ("120", "1.5", "1e2", "10e-1")]  #317 (line in Coconut source)
    assert numbers == [120, 1.5, 100, 1.0] and [type(n) for n in numbers] == [  #318 (line in Coconut source)
        int, float, int, float]  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_numbers)  #293 (line in Coconut source)


def test_word8s() -> None:  #323 (line in Coconut source)
    @do  #324 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"W": lambda: not TYPE_CHECKING and W, "_coconut": lambda: not TYPE_CHECKING and _coconut, "int": lambda: not TYPE_CHECKING and int, "bytes": lambda: not TYPE_CHECKING and bytes})  #325 (line in Coconut source)
    async def packet() -> W.Parser[(_coconut.typing.Tuple[int, bytes])]:  #325 (line in Coconut source)
        kind = await W.anyWord8  #326 (line in Coconut source)
        size = await W.anyWord8  #327 (line in Coconut source)
        return W.take(size).__fmap__(lambda payload: (kind, payload))  #328 (line in Coconut source)


    assert W.parseOnly(packet(), b"\x01\x03abcd") == Right((1, b"abc"))  #330 (line in Coconut source)
    assert in_pieces(packet(), b"\x01\x03abc") == Done(b"", (1, b"abc"))  #331 (line in Coconut source)
    assert W.parseOnly(W.word8(1), b"\x02") == Left("1: Failed reading: satisfy")  #332 (line in Coconut source)
    assert W.parseOnly(W.notWord8(1), b"\x01") == Left("not 1: Failed reading: satisfy")  #333 (line in Coconut source)
    assert (  #334 (line in Coconut source)
        W.parse(W.peekWord8, b"a") == Done(b"a", Just(97))  #335 (line in Coconut source)
        and W.parse(W.peekWord8_, b"a") == Done(b"a", 97))  #336 (line in Coconut source)
    assert (  #338 (line in Coconut source)
        W.parse(W.takeWhile(W.inClass("a-c")), b"abcd") == Done(b"d", b"abc")  #339 (line in Coconut source)
        and W.notInClass("a")(98))  #340 (line in Coconut source)
    assert W.parse(W.takeWhileIncluding((_coconut_complex_partial(_coconut.operator.ne, {1: 0}, 2, ()))), b"ab\x00c") == Done(b"c", b"ab\x00")  #342 (line in Coconut source)
    assert in_pieces(W.takeWhileIncluding((_coconut_complex_partial(_coconut.operator.ne, {1: 0}, 2, ()))), b"ab\x00c") == Done(b"c", b"ab\x00")  #343 (line in Coconut source)
    assert W.parseOnly(W.takeWhileIncluding((_coconut_complex_partial(_coconut.operator.ne, {1: 0}, 2, ()))), b"ab") == Left(  #344 (line in Coconut source)
        "Failed reading: takeWhileIncluding reached end of input")  #345 (line in Coconut source)
    assert (  #347 (line in Coconut source)
        W.parse(W.getChunk, b"ab") == Done(b"ab", Just(b"ab"))  #348 (line in Coconut source)
        and W.parseOnly(W.getChunk, b"") == Right(nothing))  #349 (line in Coconut source)
    assert (  #351 (line in Coconut source)
        W.parseOnly(  #352 (line in Coconut source)
            W.runScanner(0, lambda n, w: Just(n + w) if n < 200 else nothing), b"abcd")  #353 (line in Coconut source)
        == Right((b"abc", 294)))  #355 (line in Coconut source)
    assert W.parseOnly((_coconut_op_U2a_U3e)(W.string(b"ab"), W.takeByteString), b"abcd") == Right(b"cd")  #357 (line in Coconut source)
    assert W.parseOnly((_coconut_op_U3c_U2a)((_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(W.skip((_coconut_complex_partial(_coconut.operator.eq, {1: 97}, 2, ()))), W.takeTill((_coconut_complex_partial(_coconut.operator.eq, {1: 99}, 2, ())))), W.skipWhile((_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ())))), W.endOfInput), b"abcd") == Right(  #358 (line in Coconut source)
        b"b")  #359 (line in Coconut source)
    assert (  #361 (line in Coconut source)
        W.parseOnly(W.satisfyWith(chr, isAlpha), b"a") == Right("a")  #362 (line in Coconut source)
        and W.parseOnly(W.takeWhile1((_coconut_complex_partial(_coconut.operator.gt, {1: 99}, 2, ()))), b"dea") == Right(b"de"))  #363 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_word8s)  #323 (line in Coconut source)


def test_char8() -> None:  #367 (line in Coconut source)
    @do  #368 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"C": lambda: not TYPE_CHECKING and C, "_coconut": lambda: not TYPE_CHECKING and _coconut, "bytes": lambda: not TYPE_CHECKING and bytes})  #369 (line in Coconut source)
    async def header() -> C.Parser[(_coconut.typing.Tuple[bytes, bytes])]:  #369 (line in Coconut source)
        name = await C.takeWhile1(C.notInClass(":\r\n"))  #370 (line in Coconut source)
        await C.char(":")  #371 (line in Coconut source)
        await C.skipSpace  #372 (line in Coconut source)
        value = await C.takeTill(lambda c: c in "\r\n")  #373 (line in Coconut source)
        return C.endOfLine.__fmap__(const((name, value)))  #374 (line in Coconut source)


    headers = (_coconut_op_U3c_U2a)(C.many_(header()), C.endOfLine)  #376 (line in Coconut source)
    text = b"Host: example.com\r\nAccept: */*\r\n\r\n"  #377 (line in Coconut source)
    expected = [(b"Host", b"example.com"), (b"Accept", b"*/*")]  #378 (line in Coconut source)
    assert C.parse(headers, text) == Done(b"", expected)  #379 (line in Coconut source)
    assert [in_pieces(headers, text, n) for n in (1, 2, 5)] == [Done(b"", expected),] * 3  #380 (line in Coconut source)
    assert (  #381 (line in Coconut source)
        C.parse(C.char("a"), b"ab") == Done(b"b", "a")  #382 (line in Coconut source)
        and C.parse(C.char8("a"), b"ab") == Done(b"b", 97))  #383 (line in Coconut source)
    assert C.parseOnly(C.notChar("a"), b"a") == Left("not a: Failed reading: satisfy")  #385 (line in Coconut source)
    assert (  #386 (line in Coconut source)
        C.parse(C.peekChar, b"a") == Done(b"a", Just("a"))  #387 (line in Coconut source)
        and C.parse(C.peekChar_, b"a") == Done(b"a", "a"))  #388 (line in Coconut source)
    assert C.parseOnly(C.stringCI(b"HTTP"), b"http") == Right(b"http") and in_pieces(C.stringCI(b"ab"), b"AB") == Done(  #390 (line in Coconut source)
        b"", b"AB")  #391 (line in Coconut source)
    assert ([  #393 (line in Coconut source)
            C.parseOnly(p, b"-12.5e1")  #395 (line in Coconut source)
            for p in (C.double, C.scientific, C.rational, C.number)]  #396 (line in Coconut source)
        == [Right(-125),] * 4)  #398 (line in Coconut source)
    assert in_pieces(C.double, b"1.5e1") == Done(b"", 15.0)  #400 (line in Coconut source)
    assert (  #401 (line in Coconut source)
        C.parseOnly(C.signed(C.decimal), b"-12") == Right(-12)  #402 (line in Coconut source)
        and C.parseOnly(C.hexadecimal, b"fF") == Right(255))  #403 (line in Coconut source)
    assert (  #405 (line in Coconut source)
        C.parseOnly(  #406 (line in Coconut source)
            C.scan(0, lambda n, c: Just(n + 1) if n < 2 and c.isalpha() else nothing),  #407 (line in Coconut source)
            b"abc")  #408 (line in Coconut source)
        == Right(b"ab"))  #410 (line in Coconut source)
    letters = [  #412 (line in Coconut source)
        chr(n)  #413 (line in Coconut source)
        for n in range(256)  #414 (line in Coconut source)
        if C.isAlpha_iso8859_15(chr(n)) and not C.isAlpha_ascii(chr(n))]  #415 (line in Coconut source)
    # (in ISO-8859-15, these are letters that aren't at the same place in Unicode)
    assert [c for c in letters if not c.isalpha()] == [  #418 (line in Coconut source)
        "\xa6", "\xa8", "\xb4", "\xb8", "\xbc", "\xbd", "\xbe"]  #419 (line in Coconut source)
    assert (  #421 (line in Coconut source)
        C.isSpace("\v")  #422 (line in Coconut source)
        and not C.isSpace("\xa0")  #423 (line in Coconut source)
        and C.isSpace_w8(32)  #424 (line in Coconut source)
        and C.isDigit_w8(48))  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_char8)  #367 (line in Coconut source)


def test_lazy() -> None:  #429 (line in Coconut source)
    pieces = iter(["1,2", "", "3", ",4 ", "5", "6"])  #430 (line in Coconut source)
    result: T.Any = L.parse(sepBy(decimal, char(",")), pieces)  #431 (line in Coconut source)
    # (the pieces that it doesn't need are still there)
    assert result.x == [1, 23, 4] and next(pieces) == "5"  #433 (line in Coconut source)
    assert list(result.rest) == [" ", "6"]  #434 (line in Coconut source)
    assert (  #435 (line in Coconut source)
        L.parseOnly(takeText, ["ab", "c"]) == Right("abc")  #436 (line in Coconut source)
        and L.parseOnly(takeText, []) == Right(""))  #437 (line in Coconut source)
    assert L.parse(decimal, "12") == Done("", 12) and L.parseOnly(char("a"), ["b",]) == Left(  #439 (line in Coconut source)
        "'a': Failed reading: satisfy")  #440 (line in Coconut source)
    assert (  #442 (line in Coconut source)
        WL.parseOnly(WL.takeByteString, [b"ab", b"c"]) == Right(b"abc")  #443 (line in Coconut source)
        and WL.parseOnly(WL.takeByteString, []) == Right(b""))  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lazy)  #429 (line in Coconut source)


def test_many_pieces() -> None:  #448 (line in Coconut source)
    piece = b"x" * 1000  #449 (line in Coconut source)
    assert WL.parseOnly((_coconut_op_U3c_U2a)(WL.take(10000000), WL.endOfInput), [piece,] * 10000) == Right(  #450 (line in Coconut source)
        piece * 10000)  #451 (line in Coconut source)
    assert WL.parseOnly(WL.takeByteString, [piece,] * 10000) == Right(piece * 10000)  #453 (line in Coconut source)
    # a Partial can be given different input more than once
    partial = feed(parse(take(3), "a"), "b")  #455 (line in Coconut source)
    assert [feed(partial, s) for s in ("cd", "e", "")] == [  #456 (line in Coconut source)
        Done("d", "abc"), Done("", "abe"), Fail("ab", [], "not enough input")]  #457 (line in Coconut source)
    assert in_pieces((_coconut_op_U2a_U3e)(char("a"), match_(take(3))), "abcde") == Done("e", ("bcd", "bcd"))  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_many_pieces)  #448 (line in Coconut source)


def test_types() -> None:  #462 (line in Coconut source)
    assert (  #463 (line in Coconut source)
        [Types.chunkElemToChar(x) for x in ("a", 97)] == ["a", "a"]  #464 (line in Coconut source)
        and (isinstance)(setting(), Types.Parser))  #465 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_types)  #462 (line in Coconut source)


def test_pieces_make_no_difference() -> None:  #469 (line in Coconut source)
    # (from QC.Rechunked: how the input is divided up doesn't change the result)
    parsers = [  #471 (line in Coconut source)
        takeWhile(isAlpha),  #472 (line in Coconut source)
        takeWhile1(isDigit),  #473 (line in Coconut source)
        string("ab"),  #474 (line in Coconut source)
        stringCI("aB"),  #475 (line in Coconut source)
        many(letter),  #476 (line in Coconut source)
        double,  #477 (line in Coconut source)
        sepBy(decimal, char(",")),  #478 (line in Coconut source)
        takeTill(isSpace),  #479 (line in Coconut source)
        endOfInput,  #480 (line in Coconut source)
        match_(many((_coconut_op_U3c_U7c_U3e)(string("a"), string("bb")))),  #481 (line in Coconut source)
        scan(3, lambda n, _: Just(n - 1) if n else nothing),  #482 (line in Coconut source)
        peekChar, atEnd, (_coconut_op_U2a_U3e)(AC.lookAhead(take(2)), take(1)), (_coconut_op_U3c_U7c_U3e)(asciiCI("ab"), takeText)]  #483 (line in Coconut source)

    @_coconut_tco  #486 (line in Coconut source)
    def same(chars: T.List[int], size: int) -> bool:  #486 (line in Coconut source)
        _coconut_where_s_0 = "".join(["aAbB1.,e- "[_coconut_comp_n % 10] for _coconut_comp_n in chars])  #490 (line in Coconut source)

        return _coconut_tail_call_of(all)(  #487 (line in Coconut source)
            (in_pieces(p, _coconut_where_s_0, abs(size) + 1) == feed(parse(p, _coconut_where_s_0), "") for p in parsers))  #488 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(same, None, lambda: {"T": lambda: T, "int": lambda: int, "bool": lambda: bool})  #486 (line in Coconut source)


    assert isSuccess(unIO(quickCheckResult(same)))  #492 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pieces_make_no_difference)  #469 (line in Coconut source)
