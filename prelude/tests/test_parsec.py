#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6cf03a8a

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/tests/test_parsec.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Text.Parsec and Text.Parsec.Expr."""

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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



import sys  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)

from prelude.base.classes import pure  #6 (line in Coconut source)
from prelude.base.types import Just  #7 (line in Coconut source)
from prelude.base.types import nothing  #7 (line in Coconut source)
from prelude.base.types import Left  #7 (line in Coconut source)
from prelude.base.types import Right  #7 (line in Coconut source)
from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.tests.helpers import raised  #9 (line in Coconut source)
from prelude.Text.Parsec import parse  #10 (line in Coconut source)
from prelude.Text.Parsec import runParser  #10 (line in Coconut source)
from prelude.Text.Parsec import char  #10 (line in Coconut source)
from prelude.Text.Parsec import string  #10 (line in Coconut source)
from prelude.Text.Parsec import string_  #10 (line in Coconut source)
from prelude.Text.Parsec import digit  #10 (line in Coconut source)
from prelude.Text.Parsec import letter  #10 (line in Coconut source)
from prelude.Text.Parsec import spaces  #10 (line in Coconut source)
from prelude.Text.Parsec import many  #10 (line in Coconut source)
from prelude.Text.Parsec import many1  #10 (line in Coconut source)
from prelude.Text.Parsec import sepBy  #10 (line in Coconut source)
from prelude.Text.Parsec import sepEndBy  #10 (line in Coconut source)
from prelude.Text.Parsec import between  #10 (line in Coconut source)
from prelude.Text.Parsec import try_  #10 (line in Coconut source)
from prelude.Text.Parsec import eof  #10 (line in Coconut source)
from prelude.Text.Parsec import label  #10 (line in Coconut source)
from prelude.Text.Parsec import lazy  #10 (line in Coconut source)
from prelude.Text.Parsec import oneOf  #10 (line in Coconut source)
from prelude.Text.Parsec import noneOf  #10 (line in Coconut source)
from prelude.Text.Parsec import anyChar  #10 (line in Coconut source)
from prelude.Text.Parsec import option  #10 (line in Coconut source)
from prelude.Text.Parsec import optionMaybe  #10 (line in Coconut source)
from prelude.Text.Parsec import choice  #10 (line in Coconut source)
from prelude.Text.Parsec import count  #10 (line in Coconut source)
from prelude.Text.Parsec import chainl1  #10 (line in Coconut source)
from prelude.Text.Parsec import chainr1  #10 (line in Coconut source)
from prelude.Text.Parsec import manyTill  #10 (line in Coconut source)
from prelude.Text.Parsec import notFollowedBy  #10 (line in Coconut source)
from prelude.Text.Parsec import lookAhead  #10 (line in Coconut source)
from prelude.Text.Parsec import getPosition  #10 (line in Coconut source)
from prelude.Text.Parsec import getState  #10 (line in Coconut source)
from prelude.Text.Parsec import modifyState  #10 (line in Coconut source)
from prelude.Text.Parsec import sourceLine  #10 (line in Coconut source)
from prelude.Text.Parsec import sourceColumn  #10 (line in Coconut source)
from prelude.Text.Parsec import skipMany1  #10 (line in Coconut source)
from prelude.Text.Parsec import endBy  #10 (line in Coconut source)
from prelude.Text.Parsec import unexpected  #10 (line in Coconut source)
from prelude.Text.Parsec import parserFail  #10 (line in Coconut source)
from prelude.Text.Parsec import _coconut_op_U3c_U3f_U3e  #50 (line in Coconut source)
from prelude.Text.Parsec.Language import haskellDef  #51 (line in Coconut source)
from prelude.Text.Parsec.Language import javaStyle  #51 (line in Coconut source)
from prelude.Text.Parsec.Token import makeTokenParser  #52 (line in Coconut source)
from prelude.Text.Parsec.Expr import buildExpressionParser  #53 (line in Coconut source)
from prelude.Text.Parsec.Expr import Infix  #53 (line in Coconut source)
from prelude.Text.Parsec.Expr import Prefix  #53 (line in Coconut source)
from prelude.Text.Parsec.Expr import Postfix  #53 (line in Coconut source)
from prelude.Text.Parsec.Expr import AssocLeft  #53 (line in Coconut source)
from prelude.Text.Parsec.Expr import AssocRight  #53 (line in Coconut source)
from prelude.Text.Parsec.Expr import AssocNone  #53 (line in Coconut source)
from prelude import _coconut_op_U3c_U7c_U3e  #62 (line in Coconut source)
from prelude import _coconut_op_U3c_U24_U3e  #62 (line in Coconut source)
from prelude import _coconut_op_U2a_U3e  #62 (line in Coconut source)
from prelude import _coconut_op_U3c_U2a  #62 (line in Coconut source)


def ok(p: T.Any, s: str) -> T.Any:  #65 (line in Coconut source)
    _coconut_case_match_to_0 = parse(p, "", s)  #66 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #67 (line in Coconut source)
    if TYPE_CHECKING:  #67 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #67 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #67 (line in Coconut source)
        x = _coconut.unmatched  #67 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #67 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #67 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #67 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #67 (line in Coconut source)
            _coconut_case_match_check_0 = True  #67 (line in Coconut source)
    if _coconut_case_match_check_0:  #67 (line in Coconut source)
        x = _coconut_match_set_name_x  #67 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #67 (line in Coconut source)
        return x  #68 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #69 (line in Coconut source)
        if TYPE_CHECKING:  #69 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #69 (line in Coconut source)
            _coconut_match_set_name_e = _coconut.unmatched  #69 (line in Coconut source)
            e = _coconut.unmatched  #69 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #69 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #69 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #69 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_1[0]  #69 (line in Coconut source)
                _coconut_case_match_check_0 = True  #69 (line in Coconut source)
        if _coconut_case_match_check_0:  #69 (line in Coconut source)
            e = _coconut_match_set_name_e  #69 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #69 (line in Coconut source)
            raise AssertionError(str(e))  #70 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #66 (line in Coconut source)
        if TYPE_CHECKING:  #66 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #66 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #66 (line in Coconut source)
                _coconut.match_already_handled()  #66 (line in Coconut source)
            else:  #66 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #66 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #66 (line in Coconut source)

    raise TypeError("not an Either")  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ok)  #65 (line in Coconut source)


def err(p: T.Any, s: str, name: str="") -> str:  #74 (line in Coconut source)
    _coconut_case_match_to_1 = parse(p, name, s)  #75 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #76 (line in Coconut source)
    if TYPE_CHECKING:  #76 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #76 (line in Coconut source)
        _coconut_match_set_name_e = _coconut.unmatched  #76 (line in Coconut source)
        e = _coconut.unmatched  #76 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #76 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #76 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #76 (line in Coconut source)
            _coconut_match_set_name_e = _coconut_match_temp_2[0]  #76 (line in Coconut source)
            _coconut_case_match_check_1 = True  #76 (line in Coconut source)
    if _coconut_case_match_check_1:  #76 (line in Coconut source)
        e = _coconut_match_set_name_e  #76 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #76 (line in Coconut source)
        return str(e)  #77 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #78 (line in Coconut source)
        if TYPE_CHECKING:  #78 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #78 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #78 (line in Coconut source)
            x = _coconut.unmatched  #78 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #78 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #78 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #78 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3[0]  #78 (line in Coconut source)
                _coconut_case_match_check_1 = True  #78 (line in Coconut source)
        if _coconut_case_match_check_1:  #78 (line in Coconut source)
            x = _coconut_match_set_name_x  #78 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #78 (line in Coconut source)
            raise AssertionError(f"expected a parse error, got {x!r}")  #79 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #75 (line in Coconut source)
        if TYPE_CHECKING:  #75 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #75 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #75 (line in Coconut source)
                _coconut.match_already_handled()  #75 (line in Coconut source)
            else:  #75 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #75 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #75 (line in Coconut source)

    raise TypeError("not an Either")  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(err)  #74 (line in Coconut source)


number = (_coconut_op_U3c_U3f_U3e)(((_coconut_op_U3c_U24_U3e)((_coconut_base_compose("".join, (int, 0, False))), many1(digit))), "number")  #83 (line in Coconut source)


def test_parsec_basics() -> None:  #86 (line in Coconut source)
    assert ok((_coconut_op_U3c_U2a)(sepBy(number, char(",")), eof), "1,22,333") == [1, 22, 333]  #87 (line in Coconut source)
    assert ok(many(letter), "abc1") == ["a", "b", "c"]  #88 (line in Coconut source)
    assert ok((_coconut_op_U3c_U7c_U3e)(string("let"), string("in")), "in") == "in"  #89 (line in Coconut source)
    assert ok(between(char("("), char(")"), number), "(42)") == 42  #90 (line in Coconut source)
    assert ok(option(0, number), "x") == 0  #91 (line in Coconut source)
    assert ok(optionMaybe(number), "7") == Just(7)  #92 (line in Coconut source)
    assert ok(optionMaybe(number), "") == nothing  #93 (line in Coconut source)
    assert ok(choice([string("a"), string("b")]), "b") == "b"  #94 (line in Coconut source)
    assert ok(count(3, anyChar), "abcd") == ["a", "b", "c"]  #95 (line in Coconut source)
    assert ok(manyTill(anyChar, try_(string("-->"))), "ab-c-->") == ["a", "b", "-", "c"]  #96 (line in Coconut source)
    assert ok(sepEndBy(number, char(";")), "1;2;") == [1, 2]  #97 (line in Coconut source)
    assert ok(endBy(number, char(";")), "1;2;") == [1, 2]  #98 (line in Coconut source)
    assert ok((_coconut_op_U2a_U3e)(lookAhead(string("ab")), string("abc")), "abc") == "abc"  #99 (line in Coconut source)
    assert ok((many)(noneOf("\"")), "ab\"") == ["a", "b"]  #100 (line in Coconut source)
    assert ok((many1)(oneOf("xyz")), "zyxa") == ["z", "y", "x"]  #101 (line in Coconut source)
    assert ok((_coconut_op_U2a_U3e)(skipMany1(char(" ")), number), "   5") == 5  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parsec_basics)  #86 (line in Coconut source)


def test_parsec_do_notation() -> None:  #105 (line in Coconut source)
    @do  #106 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #107 (line in Coconut source)
    def assignment() -> T.Generator[T.Any, T.Any, T.Any]:  #107 (line in Coconut source)
        name = yield many1(letter)  #108 (line in Coconut source)
        yield (_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(spaces, char("=")), spaces)  #109 (line in Coconut source)
        value = yield number  #110 (line in Coconut source)
        return (str("".join(name)), value)  #111 (line in Coconut source)


    assert ok(sepBy(assignment(), (_coconut_op_U2a_U3e)(char(";"), spaces)), "x = 1; yy=22") == [  #113 (line in Coconut source)
        ("x", 1), ("yy", 22)]  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parsec_do_notation)  #105 (line in Coconut source)


def test_parsec_errors() -> None:  #118 (line in Coconut source)
    p = (_coconut_op_U3c_U2a)(sepBy(number, char(",")), eof)  #119 (line in Coconut source)
    assert (  #120 (line in Coconut source)
        err(p, "1,x", "input")  #121 (line in Coconut source)
        == '"input" (line 1, column 3):\nunexpected "x"\nexpecting number')  #122 (line in Coconut source)
    assert (  #124 (line in Coconut source)
        err(p, "1;", "")  #125 (line in Coconut source)
        == '(line 1, column 2):\nunexpected \';\'\nexpecting digit, "," or end of input')  #126 (line in Coconut source)
    assert (  #128 (line in Coconut source)
        err(number, "")  #129 (line in Coconut source)
        == "(line 1, column 1):\nunexpected end of input\nexpecting number")  #130 (line in Coconut source)
    assert (  #132 (line in Coconut source)
        err((_coconut_op_U2a_U3e)(char("a"), char("b")), "a\n\tc")  #133 (line in Coconut source)
        == '(line 1, column 2):\nunexpected "\\n"\nexpecting "b"')  #134 (line in Coconut source)
    assert (  #136 (line in Coconut source)
        err((_coconut_op_U3c_U7c_U3e)((_coconut_op_U2a_U3e)(string("ab"), char("x")), pure("y")), "abc")  #137 (line in Coconut source)
        == '(line 1, column 3):\nunexpected "c"\nexpecting "x"')  #138 (line in Coconut source)
    assert (  #140 (line in Coconut source)
        err((_coconut_op_U2a_U3e)(many(char(" ")), ((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(char("\n"), char("\t")), char("x")))), "  \n\ty")  #141 (line in Coconut source)
        == '(line 2, column 9):\nunexpected "y"\nexpecting "x"')  #142 (line in Coconut source)
    assert (  #144 (line in Coconut source)
        err((_coconut_op_U3c_U3f_U3e)(unexpected("thing"), "other"), "")  #145 (line in Coconut source)
        == "(line 1, column 1):\nunexpected thing\nexpecting other")  #146 (line in Coconut source)
    assert err(eof, "z") == "(line 1, column 1):\nunexpected 'z'\nexpecting end of input"  #148 (line in Coconut source)
    assert err(parserFail("custom"), "") == "(line 1, column 1):\ncustom"  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parsec_errors)  #118 (line in Coconut source)


def test_parsec_committed_choice_and_try() -> None:  #152 (line in Coconut source)
    # string consumes "le" before failing, so <|> doesn't try the second branch
    assert "unexpected" in err((_coconut_op_U3c_U7c_U3e)(string("let"), string("lex")), "lex")  #154 (line in Coconut source)
    assert ok((_coconut_op_U3c_U7c_U3e)(try_(string("let")), string("lex")), "lex") == "lex"  #155 (line in Coconut source)
    assert ok((_coconut_op_U3c_U7c_U3e)(string_("let"), string("lex")), "lex") == "lex"  #156 (line in Coconut source)
    keyword = (lambda s: try_((_coconut_op_U3c_U2a)(string(s), notFollowedBy(letter))))  #157 (line in Coconut source)
    assert ok((_coconut_op_U3c_U7c_U3e)(keyword("let"), ((_coconut_op_U3c_U24_U3e)(("".join), many1(letter)))), "lets") == "lets"  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parsec_committed_choice_and_try)  #152 (line in Coconut source)


def test_parsec_state_and_position() -> None:  #161 (line in Coconut source)
    @do  #162 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #163 (line in Coconut source)
    def counted() -> T.Generator[T.Any, T.Any, T.Any]:  #163 (line in Coconut source)
        yield many((_coconut_op_U2a_U3e)(char("a"), modifyState((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))))  #164 (line in Coconut source)
        pos = yield getPosition  #165 (line in Coconut source)
        n = yield getState  #166 (line in Coconut source)
        return (n, sourceLine(pos), sourceColumn(pos))  #167 (line in Coconut source)


    assert runParser(counted(), 0, "", "aaa") == Right((3, 1, 4))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parsec_state_and_position)  #161 (line in Coconut source)


def test_parsec_chains_and_expressions() -> None:  #172 (line in Coconut source)
    sym = (lambda s: (_coconut_op_U3c_U2a)(string(s), spaces))  #173 (line in Coconut source)
    num = (_coconut_op_U3c_U2a)(number, spaces)  #174 (line in Coconut source)
    assert ok(chainl1(num, (_coconut_op_U2a_U3e)(sym("-"), pure((_coconut_minus)))), "10 - 3 - 2") == 5  #175 (line in Coconut source)
    assert ok(chainr1(num, (_coconut_op_U2a_U3e)(sym("^"), pure((_coconut.operator.pow)))), "2 ^ 3 ^ 2") == 512  #176 (line in Coconut source)

    @_coconut_tco  #178 (line in Coconut source)
    def binary(s: str, f: T.Any, assoc: T.Any) -> Infix:  #178 (line in Coconut source)
        return _coconut_tail_call_of(Infix)((_coconut_op_U2a_U3e)(sym(s), pure(f)), assoc)  #178 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(binary, None, lambda: {"str": lambda: str, "T": lambda: T, "Infix": lambda: Infix})  #178 (line in Coconut source)


    table = [  #180 (line in Coconut source)
        [Prefix((_coconut_op_U2a_U3e)(sym("-"), pure((_coconut_minus)))),],  #181 (line in Coconut source)
        [Postfix((_coconut_op_U2a_U3e)(sym("!"), pure(lambda n: n * 10))),],  #182 (line in Coconut source)
        [binary("^", (_coconut.operator.pow), AssocRight()),],  #183 (line in Coconut source)
        [binary("*", (_coconut.operator.mul), AssocLeft()), binary("/", (_coconut.operator.floordiv), AssocLeft())],  #184 (line in Coconut source)
        [binary("+", (_coconut.operator.add), AssocLeft()), binary("-", (_coconut_minus), AssocLeft())],  #185 (line in Coconut source)
        [binary("==", (_coconut.operator.eq), AssocNone()),]]  #186 (line in Coconut source)
    expr = buildExpressionParser(table, lazy(lambda: term))  #188 (line in Coconut source)
    term = (_coconut_op_U3c_U7c_U3e)(between(sym("("), sym(")"), expr), num)  #189 (line in Coconut source)
    whole = (_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(spaces, expr), eof)  #190 (line in Coconut source)
    assert ok(whole, "1 + 2 * -3") == -5  #191 (line in Coconut source)
    assert ok(whole, " (1 + 2) * 3 ^ 2 ^ 1 ") == 27  #192 (line in Coconut source)
    assert ok(whole, "2! - 1") == 19  #193 (line in Coconut source)
    assert ok(whole, "7 - 2 - 1 == 4") is True  #194 (line in Coconut source)
    assert "ambiguous use of a non associative operator" in err(whole, "1 == 1 == 1")  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parsec_chains_and_expressions)  #172 (line in Coconut source)


def test_parsec_stack_safety() -> None:  #198 (line in Coconut source)
    limit = sys.getrecursionlimit()  #199 (line in Coconut source)
    sys.setrecursionlimit(400)  #200 (line in Coconut source)
    try:  #201 (line in Coconut source)
        assert len(ok(many(char("a")), "a" * 20000)) == 20000  #202 (line in Coconut source)
        assert ok(sepBy(number, char(",")), ",".join(["1",] * 5000)) == [1,] * 5000  #203 (line in Coconut source)
        nested = lazy(lambda: (_coconut_op_U3c_U7c_U3e)(between(char("("), char(")"), nested), pure(0)))  #204 (line in Coconut source)
        assert ok((_coconut_op_U3c_U2a)(nested, eof), "(" * 3000 + ")" * 3000) == 0  #205 (line in Coconut source)
        assert (  #206 (line in Coconut source)
            ok(chainl1(number, (_coconut_op_U2a_U3e)(char("+"), pure((_coconut.operator.add)))), "+".join(["1",] * 5000)) == 5000)  #207 (line in Coconut source)
    finally:  #209 (line in Coconut source)
        sys.setrecursionlimit(limit)  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parsec_stack_safety)  #198 (line in Coconut source)


def test_parsec_token() -> None:  #213 (line in Coconut source)
    lexer = makeTokenParser(haskellDef)  #214 (line in Coconut source)
    whole = (lambda p: (_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(lexer.whiteSpace, p), eof))  #215 (line in Coconut source)
    assert ok(whole(lexer.parens(lexer.commaSep(lexer.integer))), "( 1, -2 {- two {- nested -} -}, 3 ) -- end") == [  #216 (line in Coconut source)
        1, -2, 3]  #217 (line in Coconut source)
    assert ok(whole(lexer.identifier), "foo'") == "foo'"  #219 (line in Coconut source)
    assert "unexpected reserved word \"let\"" in err(whole(lexer.identifier), "let")  #220 (line in Coconut source)
    assert ok(whole(lexer.reserved("let")), "let ") == ()  #221 (line in Coconut source)
    assert (  #222 (line in Coconut source)
        err(whole(lexer.reserved("let")), "lets")  #223 (line in Coconut source)
        == "(line 1, column 5):\nunexpected 's'\nexpecting end of \"let\"")  #224 (line in Coconut source)
    assert ok(whole(lexer.operator), "<+>") == "<+>"  #226 (line in Coconut source)
    assert "reserved operator" in err(whole(lexer.operator), "->")  #227 (line in Coconut source)
    assert ok(whole(lexer.stringLiteral), r'"a\nb\"c\65\x41\&d\   \e"') == 'a\nb"cAAde'  #228 (line in Coconut source)
    assert ok(whole(lexer.charLiteral), r"'\t'") == "\t"  #229 (line in Coconut source)
    assert ok(whole(lexer.naturalOrFloat), "3.5e2") == Right(350.0)  #230 (line in Coconut source)
    assert ok(whole(lexer.naturalOrFloat), "0x1F") == Left(31)  #231 (line in Coconut source)
    assert ok(whole(lexer.natural), "0o17") == 15  #232 (line in Coconut source)
    assert ok(whole(lexer.brackets(lexer.semiSep1(lexer.natural))), "[1; 2]") == [1, 2]  #233 (line in Coconut source)
    java = makeTokenParser(javaStyle._replace(reservedNames=["class",]))  #234 (line in Coconut source)
    assert ok((_coconut_op_U2a_U3e)(java.whiteSpace, java.reserved("class")), "/* c */ CLASS") == ()  #235 (line in Coconut source)
    assert "reserved word" in err(java.identifier, "Class")  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parsec_token)  #213 (line in Coconut source)


def test_parsec_not_a_parser() -> None:  #239 (line in Coconut source)
    wrong: T.Any = ["a", "b"]  #240 (line in Coconut source)
    errors = [  #241 (line in Coconut source)
        str(raised(lambda: label(wrong, "letters"))),  #242 (line in Coconut source)
        str(raised(lambda: parse(wrong, "", "ab")))]  #243 (line in Coconut source)
    assert errors == ["expected a Parsec, but got ['a', 'b']",] * 2  #245 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parsec_not_a_parser)  #239 (line in Coconut source)
