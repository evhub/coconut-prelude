#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x43797d8f

# Compiled with Coconut version 3.4.0-post_dev14
# This file was compiled from ../../prelude-source/tests/test_megaparsec.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Text.Megaparsec, most of them from the megaparsec package's own test suite."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev14', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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
from decimal import Decimal  #4 (line in Coconut source)

import pytest  #6 (line in Coconut source)

from prelude import Just  #8 (line in Coconut source)
from prelude import nothing  #8 (line in Coconut source)
from prelude import Left  #8 (line in Coconut source)
from prelude import Right  #8 (line in Coconut source)
from prelude import eq  #8 (line in Coconut source)
from prelude import gt  #8 (line in Coconut source)
from prelude import fmap  #8 (line in Coconut source)
from prelude import pure  #8 (line in Coconut source)
from prelude import mempty  #8 (line in Coconut source)
from prelude import do  #8 (line in Coconut source)
from prelude import unIO  #8 (line in Coconut source)
from prelude import _coconut_op_U3c_U7c_U3e  #8 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #8 (line in Coconut source)
from prelude import _coconut_op_U3c_U2a  #8 (line in Coconut source)
from prelude import _coconut_op_U2a_U3e  #8 (line in Coconut source)
from prelude import _coconut_op_U3c_U24_U3e  #8 (line in Coconut source)
from prelude import _coconut_op_U3c_U24  #8 (line in Coconut source)
from prelude import _coconut_op_U24_U3e  #8 (line in Coconut source)
from prelude.base.classes import empty  #18 (line in Coconut source)
from prelude.base.classes import void  #18 (line in Coconut source)
from prelude.base.classes import fail  #18 (line in Coconut source)
from prelude.base.classes import lift  #18 (line in Coconut source)
from prelude.base.foldable import asum  #19 (line in Coconut source)
from prelude.base.foldable import toList  #19 (line in Coconut source)
from prelude.Data.Char import generalCategory  #20 (line in Coconut source)
from prelude.Data.List.NonEmpty import fromList  #21 (line in Coconut source)
from prelude.Control.Monad.State import modify  #22 (line in Coconut source)
from prelude.Control.Monad.State import runStateT  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.Maybe import runMaybeT  #23 (line in Coconut source)
from prelude.Control.Monad.Combinators import many as many_of  #24 (line in Coconut source)
from prelude.Text.Megaparsec import *  # NOQA (every name)  #25 (line in Coconut source)
from prelude.Text.Megaparsec import _coconut_op_U3c_U3f_U3e  #26 (line in Coconut source)
from prelude.Text.Megaparsec.Char import *  # NOQA (every name)  #27 (line in Coconut source)
import prelude.Text.Megaparsec.Char.Lexer as L  #28 (line in Coconut source)
import prelude.Text.Megaparsec.Byte as B  #29 (line in Coconut source)
import prelude.Text.Megaparsec.Byte.Binary as Bin  #30 (line in Coconut source)
import prelude.Text.Megaparsec.Byte.Lexer as BL  #31 (line in Coconut source)
from prelude.Text.Megaparsec.Debug import dbg  #32 (line in Coconut source)
from prelude.Text.Megaparsec.Debug import dbg_  #32 (line in Coconut source)
from prelude.Text.Megaparsec.Error.Builder import err  #33 (line in Coconut source)
from prelude.Text.Megaparsec.Error.Builder import errFancy  #33 (line in Coconut source)
from prelude.Text.Megaparsec.Error.Builder import utok  #33 (line in Coconut source)
from prelude.Text.Megaparsec.Error.Builder import utoks  #33 (line in Coconut source)
from prelude.Text.Megaparsec.Error.Builder import ulabel  #33 (line in Coconut source)
from prelude.Text.Megaparsec.Error.Builder import ueof  #33 (line in Coconut source)
from prelude.Text.Megaparsec.Error.Builder import etok  #33 (line in Coconut source)
from prelude.Text.Megaparsec.Error.Builder import etoks  #33 (line in Coconut source)
from prelude.Text.Megaparsec.Error.Builder import elabel  #33 (line in Coconut source)
from prelude.Text.Megaparsec.Error.Builder import eeof  #33 (line in Coconut source)
from prelude.Text.Megaparsec.Error.Builder import fancy  #33 (line in Coconut source)


none: T.Any = mempty  #38 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #38 (line in Coconut source)


def prs(p: T.Any, s: T.Any) -> T.Any:  #41 (line in Coconut source)
    """The result of a parser, or its only error."""  #42 (line in Coconut source)
    _coconut_case_match_to_0 = parse(p, "", s)  #43 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #44 (line in Coconut source)
    if TYPE_CHECKING:  #44 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #44 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #44 (line in Coconut source)
        x = _coconut_sentinel  #44 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right):  #44 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  #44 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #44 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #44 (line in Coconut source)
            _coconut_case_match_check_0 = True  #44 (line in Coconut source)
    if _coconut_case_match_check_0:  #44 (line in Coconut source)
        x = _coconut_match_set_name_x  #44 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #44 (line in Coconut source)
        return x  #44 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #45 (line in Coconut source)
        if TYPE_CHECKING:  #45 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #45 (line in Coconut source)
            _coconut_match_set_name_bundle = _coconut_sentinel  #45 (line in Coconut source)
            bundle = _coconut_sentinel  #45 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left):  #45 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  #45 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #45 (line in Coconut source)
                _coconut_match_set_name_bundle = _coconut_match_temp_1[0]  #45 (line in Coconut source)
                _coconut_case_match_check_0 = True  #45 (line in Coconut source)
        if _coconut_case_match_check_0:  #45 (line in Coconut source)
            bundle = _coconut_match_set_name_bundle  #45 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #45 (line in Coconut source)
            return bundle.bundleErrors.head  #45 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #43 (line in Coconut source)
        if TYPE_CHECKING:  #43 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #43 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Right) or _coconut.isinstance(_coconut_case_match_to_0, Left):  #43 (line in Coconut source)
                _coconut.match_already_handled()  #43 (line in Coconut source)
            else:  #43 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #43 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #43 (line in Coconut source)

    raise _coconut_MatchError('return match parse(p, "", s):', _coconut_case_match_to_0)  #43 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(prs)  #41 (line in Coconut source)


def rest(p: T.Any, s: T.Any) -> T.Any:  #48 (line in Coconut source)
    return runParser_(p, initialState("", s))[0].stateInput  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rest)  #48 (line in Coconut source)


@_coconut_tco  #51 (line in Coconut source)
def shown(p: T.Any, s: T.Any, name: str="") -> str:  #51 (line in Coconut source)
    """The message of a parser's error."""  #52 (line in Coconut source)
    _coconut_case_match_to_1 = parse(p, name, s)  #53 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #54 (line in Coconut source)
    if TYPE_CHECKING:  #54 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #54 (line in Coconut source)
        _coconut_match_set_name_bundle = _coconut_sentinel  #54 (line in Coconut source)
        bundle = _coconut_sentinel  #54 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Left):  #54 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  #54 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #54 (line in Coconut source)
            _coconut_match_set_name_bundle = _coconut_match_temp_2[0]  #54 (line in Coconut source)
            _coconut_case_match_check_1 = True  #54 (line in Coconut source)
    if _coconut_case_match_check_1:  #54 (line in Coconut source)
        bundle = _coconut_match_set_name_bundle  #54 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #54 (line in Coconut source)
        return _coconut_tail_call_of(str)(bundle)  #54 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #55 (line in Coconut source)
        if TYPE_CHECKING:  #55 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #55 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #55 (line in Coconut source)
            x = _coconut_sentinel  #55 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Right):  #55 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  #55 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #55 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3[0]  #55 (line in Coconut source)
                _coconut_case_match_check_1 = True  #55 (line in Coconut source)
        if _coconut_case_match_check_1:  #55 (line in Coconut source)
            x = _coconut_match_set_name_x  #55 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #55 (line in Coconut source)
            return "parsed: {_coconut_format_0!r}".format(_coconut_format_0=(x))  #55 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #53 (line in Coconut source)
        if TYPE_CHECKING:  #53 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #53 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Left) or _coconut.isinstance(_coconut_case_match_to_1, Right):  #53 (line in Coconut source)
                _coconut.match_already_handled()  #53 (line in Coconut source)
            else:  #53 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #53 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #53 (line in Coconut source)

    raise _coconut_MatchError('return match parse(p, name, s):', _coconut_case_match_to_1)  #53 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(shown)  #51 (line in Coconut source)


def fails(cases: T.Any) -> None:  #58 (line in Coconut source)
    """Checks the error of each (parser, input, error, rest of the input)."""  #59 (line in Coconut source)
    assert [(prs(p, s), rest(p, s)) for p, s, _, _ in cases] == [(e, left) for _, _, e, left in cases]  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fails)  #58 (line in Coconut source)


def parses(cases: T.Any) -> None:  #63 (line in Coconut source)
    """Checks the result of each (parser, input, result, rest of the input)."""  #64 (line in Coconut source)
    assert [(prs(p, s), rest(p, s)) for p, s, _, _ in cases] == [(x, left) for _, _, x, left in cases]  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parses)  #63 (line in Coconut source)


a_or_ba: T.Any = (_coconut_op_U3c_U7c_U3e)(char("a"), ((_coconut_op_U2a_U3e)(char("b"), char("a"))))  #68 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #68 (line in Coconut source)
a_empty: T.Any = try_((_coconut_op_U2a_U3e)(char("a"), empty))  #69 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #69 (line in Coconut source)


def test_alternatives() -> None:  #72 (line in Coconut source)
    parses([((_coconut_op_U3c_U7c_U3e)(empty, pure(1)), "", 1, ""), ((_coconut_op_U3c_U7c_U3e)(chunk("ab"), chunk("abc")), "abcd", "ab", "cd"), ((_coconut_op_U3c_U7c_U3e)(chunk("abd"), chunk("abc")), "abcd", "abc", "d"), (a_or_ba, "a", "a", ""), (a_or_ba, "ba", "a", "")])  #73 (line in Coconut source)
    fails([(empty, "", err(0, none), ""), ((_coconut_op_U3c_U7c_U3e)(string("foo"), string("ba")), "bcd", err(0, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(etoks("foo"), etoks("ba")), utoks("bcd"))), "bcd"), ((_coconut_op_U3c_U7c_U3e)(string("foo"), string("ba")), "", err(0, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(etoks("foo"), etoks("ba")), ueof)), ""), (a_or_ba, "bc", err(1, (_coconut_op_U3c_U3e)(utok("c"), etok("a"))), "c"), (a_or_ba, "cb", err(0, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(utok("c"), etok("a")), etok("b"))), "cb"), (a_or_ba, "", err(0, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(ueof, etok("a")), etok("b"))), ""), ((_coconut_op_U2a_U3e)(((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(a_empty, void(char("b"))), pure(()))), char("d")), "aaa", err(0, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(utok("a"), etok("d")), etok("b"))), "aaa"), ((_coconut_op_U2a_U3e)(((_coconut_op_U3c_U7c_U3e)(a_empty, ((_coconut_op_U3c_U7c_U3e)(void(char("b")), pure(()))))), char("d")), "aaa", err(0, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(utok("a"), etok("d")), etok("b"))), "aaa"), ((_coconut_op_U3c_U7c_U3e)(try_((_coconut_op_U2a_U3e)(char("a"), char("b"))), char("c")), "ad", err(0, (_coconut_op_U3c_U3e)(utok("a"), etok("c"))), "ad"), ((_coconut_op_U3c_U7c_U3e)(try_((_coconut_op_U2a_U3e)(char("a"), char("b"))), try_((_coconut_op_U2a_U3e)(char("a"), char("c")))), "ad", err(1, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(utok("d"), etok("b")), etok("c"))), "ad"), ((_coconut_op_U3c_U7c_U3e)(try_((_coconut_op_U2a_U3e)(char("a"), char("b"))), try_((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(char("a"), char("d")), char("e")))), "adx", err(2, (_coconut_op_U3c_U3e)(utok("x"), etok("e"))), "adx")])  #80 (line in Coconut source)
    ps: T.Any = [empty, string(">>>"), empty, pure("foo")]  #113 (line in Coconut source)
    assert prs((_coconut_op_U3c_U3f_U3e)(asum(ps), "bar"), ">>") == prs((_coconut_op_U3c_U3f_U3e)(reduce((_coconut_op_U3c_U7c_U3e), ps), "bar"), ">>") == "foo"  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_alternatives)  #72 (line in Coconut source)


def test_many() -> None:  #117 (line in Coconut source)
    parses([(many(char("a")), "aaabc", ["a",] * 3, "bc"), (many(char("d")), "aaabc", [], "aaabc"), (many(char("a")), "", [], ""), (some(char("a")), "aab", ["a", "a"], "b"), ((_coconut_op_U3c_U2a)(optional(char("a")), char("b")), "ab", Just("a"), ""), ((_coconut_op_U3c_U2a)(optional(char("a")), char("b")), "b", nothing, "")])  #118 (line in Coconut source)
    fails([((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(many(char("a")), many(char("b"))), eof), "c", err(0, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(utok("c"), etok("a")), etok("b")), eeof)), "c"), (some(char("d")), "aag", err(0, (_coconut_op_U3c_U3e)(utok("a"), etok("d"))), "aag"), (some(char("d")), "", err(0, (_coconut_op_U3c_U3e)(ueof, etok("d"))), ""), (asParsec(fail("no")), "x", errFancy(0, fancy(ErrorFail("no"))), "x")])  #126 (line in Coconut source)
    with pytest.raises(ValueError):  #132 (line in Coconut source)
        parse(many(space), "", "a")  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_many)  #117 (line in Coconut source)


def test_label_and_hidden() -> None:  #136 (line in Coconut source)
    fails([((_coconut_op_U3c_U2a)(label("L", char("a")), empty), "a", err(1, none), ""), ((_coconut_op_U3c_U2a)(label("L", many(char("a"))), empty), "a", err(1, etok("a")), ""), (label("L", (_coconut_op_U2a_U3e)(char("a"), char("b"))), "ac", err(1, (_coconut_op_U3c_U3e)(utok("c"), etok("b"))), "c"), ((_coconut_op_U3c_U2a)(label("L", asParsec(pure("a"))), empty), "", err(0, none), ""), ((_coconut_op_U3c_U2a)(label("L", many(char("a"))), empty), "", err(0, elabel("L")), ""), (label("L", empty), "", err(0, elabel("L")), ""), ((_coconut_op_U3c_U2a)(label("L", (_coconut_op_U2a_U3e)(optional(char("a")), optional(char("b")))), empty), "", err(0, elabel("L")), ""), ((_coconut_op_U3c_U2a)(hidden(char("a")), empty), "a", err(1, none), ""), ((_coconut_op_U3c_U2a)(hidden(many(char("a"))), empty), "a", err(1, none), ""), (hidden((_coconut_op_U2a_U3e)(char("a"), char("b"))), "ac", err(1, (_coconut_op_U3c_U3e)(utok("c"), etok("b"))), "c"), ((_coconut_op_U3c_U2a)(hidden(many(char("a"))), empty), "", err(0, none), ""), (hidden(empty), "", err(0, none), "")])  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_label_and_hidden)  #136 (line in Coconut source)


def test_try_and_lookahead() -> None:  #153 (line in Coconut source)
    set_tab_width = updateParserState(lambda st: st._replace(statePosState=st.statePosState._replace(pstateTabWidth=3)))  #154 (line in Coconut source)
    get_tab_width = (fmap)(((lambda _coconut_obj: _coconut_obj.statePosState.pstateTabWidth) if TYPE_CHECKING else _coconut.operator.attrgetter("statePosState.pstateTabWidth")), getParserState)  #157 (line in Coconut source)
    parses([(try_(char("a")), "a", "a", ""), ((_coconut_op_U2a_U3e)(lookAhead((_coconut_op_U2a_U3e)(set_tab_width, char("a"))), get_tab_width), "a", 8, "a"), ((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(set_tab_width, char("a")), get_tab_width), "a", 3, ""), (notFollowedBy((_coconut_op_U2a_U3e)(char("a"), char("b"))), "ac", (), "ac"), (notFollowedBy(char("a")), "", (), ""), (atEnd, "", True, ""), (atEnd, "x", False, "x")])  #158 (line in Coconut source)
    fails([(try_((_coconut_op_U2a_U3e)(char("a"), char("b"))), "ac", err(1, (_coconut_op_U3c_U3e)(utok("c"), etok("b"))), "ac"), ((_coconut_op_U3c_U2a)(optional(try_((_coconut_op_U2a_U3e)(char("a"), char("b")))), empty), "ac", err(0, none), "ac"), ((_coconut_op_U3c_U2a)(lookAhead(many(char("a"))), empty), "a", err(0, none), "a"), (lookAhead((_coconut_op_U2a_U3e)(char("a"), char("b"))), "ac", err(1, (_coconut_op_U3c_U3e)(utok("c"), etok("b"))), "c"), (notFollowedBy(char("a")), "a", err(0, utok("a")), "a"), (notFollowedBy(many(char("a"))), "", err(0, ueof), ""), ((_coconut_op_U3c_U2a)(notFollowedBy((_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(char("b"), many(char("a"))), char("a"))), empty), "bb", err(0, none), "bb")])  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_try_and_lookahead)  #153 (line in Coconut source)


def test_recovery() -> None:  #178 (line in Coconut source)
    ab = (_coconut_op_U3c_U24_U3e)(Right, ((_coconut_op_U3c_U2a)(char("a"), char("b"))))  #179 (line in Coconut source)
    a_bs_b = (_coconut_op_U3c_U24_U3e)(Right, ((_coconut_op_U3c_U2a)((_coconut_op_U3c_U2a)(char("a"), many(char("b"))), char("b"))))  #180 (line in Coconut source)
    failure_ = err(1, (_coconut_op_U3c_U3e)(utok("c"), etok("b")))  #181 (line in Coconut source)
    parses([(withRecovery(const(pure(nothing)), (_coconut_op_U3c_U24_U3e)(Just, char("a"))), "abc", Just("a"), "bc"), (withRecovery(lambda e: (_coconut_op_U3c_U24)(Left(e), string("cx")), ab), "acx", Left(failure_), ""), (withRecovery(_coconut_base_compose(Left, (pure, 0, False)), ab), "acx", Left(failure_), "cx"), (withRecovery(lambda e: (_coconut_op_U3c_U24)(Left(e), string("ax")), empty), "ax", Left(err(0, none)), ""), (observing(char("a")), "ab", Right("a"), "b"), (observing((_coconut_op_U2a_U3e)(char("a"), char("b"))), "acx", Left(failure_), "cx"), (observing(empty), "x", Left(err(0, none)), "x")])  #182 (line in Coconut source)
    fails([((_coconut_op_U3c_U2a)(withRecovery(lambda e: (_coconut_op_U3c_U24)(Left(e), string("cx")), a_bs_b), empty), "acx", err(3, none), ""), (withRecovery(lambda e: (_coconut_op_U3c_U2a)((_coconut_op_U3c_U24)(Left(e), char("c")), empty), ab), "acx", failure_, "cx"), ((_coconut_op_U3c_U2a)(withRecovery(_coconut_base_compose(Left, (pure, 0, False)), a_bs_b), empty), "acx", err(1, etok("b")), "cx"), (withRecovery(lambda e: (_coconut_op_U3c_U24)(Left(e), empty), ab), "acx", failure_, "cx"), (withRecovery(lambda e: (_coconut_op_U3c_U2a)((_coconut_op_U3c_U2a)((_coconut_op_U3c_U24)(Left(e), char("a")), char("b")), empty), empty), "ax", err(0, none), "ax"), ((_coconut_op_U3c_U2a)(withRecovery(_coconut_base_compose(Left, (pure, 0, False)), (_coconut_op_U3c_U2a)(many(char("a")), empty)), empty), "bx", err(0, etok("a")), "bx"), ((_coconut_op_U2a_U3e)(observing((_coconut_op_U2a_U3e)(char("a"), char("b"))), empty), "acx", err(1, none), "cx"), ((_coconut_op_U3c_U2a)(observing(char("a")), empty), "bx", err(0, etok("a")), "bx")])  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_recovery)  #178 (line in Coconut source)


@pytest.mark.parametrize("a", range(5))  #203 (line in Coconut source)
@pytest.mark.parametrize("b", range(5))  #204 (line in Coconut source)
@pytest.mark.parametrize("c", range(5))  #205 (line in Coconut source)
def test_complex_recovery(a: int, b: int, c: int) -> None:  #206 (line in Coconut source)
    group = _coconut_base_compose(char, (_coconut_complex_partial(count_, {0: 1, 1: 3}, 3, ()), 0, False))  #207 (line in Coconut source)
    p: T.Any = withRecovery(lambda e: (_coconut_op_U3c_U24)(Left(e), group("b")), (_coconut_op_U3c_U24_U3e)(Right, group("a"))).__bind__(lambda x: group("c").__fmap__(lambda y: Right("".join(x.x + y)) if (isinstance)(x, Right) else x))  #208 (line in Coconut source)
    s = "a" * a + "b" * b + "c" * c  #211 (line in Coconut source)
    ma = etok("a") if a < 3 else none  #212 (line in Coconut source)
    expected = (err(0, (_coconut_op_U3c_U3e)(ueof, etok("a"))) if a == b == c == 0 else err(0, (_coconut_op_U3c_U3e)(utok("c"), etok("a"))) if a == b == 0 else err(3, (_coconut_op_U3c_U3e)(utok("b"), etok("c"))) if a == 0 and b > 3 else err(b, (_coconut_op_U3c_U3e)(ueof, etok("c"))) if a == c == 0 else err(b + 3, (_coconut_op_U3c_U3e)(utok("c"), eeof)) if a == 0 and c > 3 else Left(err(0, (_coconut_op_U3c_U3e)(utok("b"), etok("a")))) if a == 0 else err(3, (_coconut_op_U3c_U3e)(utok("a"), etok("c"))) if a > 3 else err(a, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(ueof, etok("c")), ma)) if b == c == 0 else err(a + 3, (_coconut_op_U3c_U3e)(utok("c"), eeof)) if b == 0 and c > 3 else Right(s) if b == 0 else err(a, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(utok("b"), etok("c")), ma)))  #213 (line in Coconut source)
    assert prs((_coconut_op_U3c_U2a)(p, eof), s) == expected  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_complex_recovery)  #203 (line in Coconut source)


def test_tokens() -> None:  #229 (line in Coconut source)
    @_coconut_tco  #230 (line in Coconut source)
    def _coconut_lambda_0(x):  #230 (line in Coconut source)
        if x == "a":  #230 (line in Coconut source)
            return _coconut_tail_call_of(Just)(x)  #230 (line in Coconut source)
        return nothing  #230 (line in Coconut source)

    is_a = _coconut_lambda_0  #230 (line in Coconut source)
    parses([(eof, "", (), ""), (token(is_a, [Tokens("a"),]), "ab", "a", "b"), (chunk("ab"), "abc", "ab", "c"), (chunk(""), "abc", "", "abc"), (string_("AbC"), "aBcd", "aBc", "d"), (char_("E"), "e", "e", ""), (takeWhileP(nothing, (_coconut_complex_partial(_coconut.operator.eq, {1: "a"}, 2, ()))), "aab", "aa", "b"), (takeWhile1P(Just("a"), (_coconut_complex_partial(_coconut.operator.eq, {1: "a"}, 2, ()))), "aab", "aa", "b"), (takeP(nothing, 2), "abc", "ab", "c"), (takeP(nothing, 0), "", "", ""), (takeRest, "abc", "abc", ""), (match_((_coconut_op_U2a_U3e)(char("a"), number)), "a12b", ("a12", 12), "b"), (anySingleBut("a"), "b", "b", ""), (oneOf("abc"), "b", "b", ""), (noneOf("abc"), "d", "d", ""), (eol, "\r\nx", "\r\n", "x"), ((_coconut_op_U2a_U3e)(hspace, takeRest), " \t\nx", "\nx", ""), (charCategory(generalCategory("$")), "$", "$", "")])  #231 (line in Coconut source)
    fails([(eof, "ab", err(0, (_coconut_op_U3c_U3e)(utok("a"), eeof)), "ab"), (token(is_a, [Tokens("a"),]), "b", err(0, (_coconut_op_U3c_U3e)(utok("b"), etok("a"))), "b"), (token(is_a, [Tokens("a"),]), "", err(0, (_coconut_op_U3c_U3e)(ueof, etok("a"))), ""), (chunk("abc"), "abd", err(0, (_coconut_op_U3c_U3e)(utoks("abd"), etoks("abc"))), "abd"), (chunk("abc"), "ab", err(0, (_coconut_op_U3c_U3e)(utoks("ab"), etoks("abc"))), "ab"), (chunk("abc"), "", err(0, (_coconut_op_U3c_U3e)(ueof, etoks("abc"))), ""), ((_coconut_op_U3c_U2a)(takeWhileP(Just("thing"), (_coconut_complex_partial(_coconut.operator.eq, {1: "a"}, 2, ()))), empty), "a", err(1, elabel("thing")), ""), (takeWhile1P(Just("thing"), (_coconut_complex_partial(_coconut.operator.eq, {1: "a"}, 2, ()))), "b", err(0, (_coconut_op_U3c_U3e)(utok("b"), elabel("thing"))), "b"), (takeP(Just("thing"), 3), "ab", err(2, (_coconut_op_U3c_U3e)(ueof, elabel("thing"))), "ab"), (eol, "x", err(0, (_coconut_op_U3c_U3e)(utok("x"), elabel("end of line"))), "x"), (unexpected(Label("bug")), "x", err(0, ulabel("bug")), "x"), (customFailure(12), "x", errFancy(0, fancy(ErrorCustom(12))), "x"), (failure(nothing, [Label("cat"),]), "x", err(0, elabel("cat")), "x")])  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tokens)  #229 (line in Coconut source)


number: T.Any = L.decimal  #268 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #268 (line in Coconut source)


def test_combinators() -> None:  #271 (line in Coconut source)
    comma = char(",")  #272 (line in Coconut source)
    x = char("x")  #273 (line in Coconut source)
    parses([(sepBy(number, comma), "1,2,3;", [1, 2, 3], ";"), (sepBy(number, comma), ";", [], ";"), (sepEndBy(number, comma), "1,2,;", [1, 2], ";"), (sepEndBy1(number, comma), "1,2;", [1, 2], ";"), (endBy(number, comma), "1,2,;", [1, 2], ";"), (endBy1(number, comma), "1,;", [1,], ";"), (between(char("("), char(")"), number), "(12)", 12, ""), (count(2, x), "xxx", ["x", "x"], "x"), (count_(1, 2, x), "xxx", ["x", "x"], "x"), (count_(2, 1, x), "xxx", [], "xxx"), (manyTill(anySingle, comma), "ab,c", ["a", "b"], "c"), (manyTill_(anySingle, number), "ab12c", (["a", "b"], 12), "c"), (someTill(anySingle, comma), ",,c", [",",], "c"), (someTill_(anySingle, comma), ",,c", ([",",], ","), "c"), (skipMany(x), "xxy", (), "y"), (skipSome(x), "xxy", (), "y"), (skipCount(2, x), "xxx", (), "x"), (skipManyTill(anySingle, number), "ab12", 12, ""), (skipSomeTill(anySingle, number), "1234", 234, ""), (eitherP(x, number), "12", Right(12), ""), (choice([x, comma]), ",", ",", ""), (option("d", x), "y", "d", "y")])  #274 (line in Coconut source)
    fails([(sepBy1(number, comma), "1,x", err(2, (_coconut_op_U3c_U3e)(utok("x"), elabel("integer"))), "x"), (endBy(number, comma), "1x", err(1, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(utok("x"), elabel("digit")), etok(","))), "x"), (count_(2, 3, x), "xy", err(1, (_coconut_op_U3c_U3e)(utok("y"), etok("x"))), "y")])  #298 (line in Coconut source)
# none of these use the stack
    n = 20000  #304 (line in Coconut source)
    nested = lazy(lambda: (_coconut_op_U3c_U7c_U3e)(between(char("("), char(")"), nested), asParsec(pure(0))))  #305 (line in Coconut source)
    assert prs(nested, "(" * n + ")" * n) == 0  #306 (line in Coconut source)
    assert len(prs(manyTill(anySingle, comma), "a" * n + ",")) == n  #307 (line in Coconut source)
    assert len(prs(sepEndBy(x, comma), "x," * n)) == n  #308 (line in Coconut source)

    @_coconut_tco  #310 (line in Coconut source)
    def count_down(i: int) -> T.Any:  #310 (line in Coconut source)
        if i == 0:  #310 (line in Coconut source)
            return _coconut_tail_call_of(asParsec)(pure(0))  #310 (line in Coconut source)
        return _coconut_tail_call_of(x.__bind__)(lambda _: count_down(i - 1))  #310 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(count_down, None, {"int": lambda: int, "T": lambda: T})  #310 (line in Coconut source)


    assert prs(count_down(n), "x" * n) == 0  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_combinators)  #271 (line in Coconut source)


def test_errors_and_state() -> None:  #314 (line in Coconut source)
    e0, e1, e2 = (err(i, etok(c)) for i, c in enumerate("abc"))  #315 (line in Coconut source)
    @_coconut_tco  #316 (line in Coconut source)
    def _coconut_lambda_1(e):  #316 (line in Coconut source)
        return _coconut_tail_call_of(FancyError)(errorOffset(e) + 5, frozenset([ErrorCustom(1),]))  #316 (line in Coconut source)

    to_custom = _coconut_lambda_1  #316 (line in Coconut source)
    p = (_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(registerParseError(e0), region(to_custom, registerParseError(e1))), registerParseError(e2)), pure(1))  #317 (line in Coconut source)
    state, result = runParser_(p, initialState("", "xyz"))  #318 (line in Coconut source)
    assert state.stateParseErrors == [e2, to_custom(e1), e0]  #319 (line in Coconut source)
    assert toList(result.x.bundleErrors) == [e0, e2, to_custom(e1)]  #320 (line in Coconut source)
    failing = (_coconut_op_U2a_U3e)(registerParseError(e2), region(to_custom, parseError(e0)))  #321 (line in Coconut source)
    assert toList(parse(failing, "", "").x.bundleErrors) == [e2, to_custom(e0)]  #322 (line in Coconut source)
    assert prs(registerFailure(Just(Label("x")), []), "") == err(0, ulabel("x"))  #323 (line in Coconut source)
    assert prs(registerFancyFailure([ErrorFail("x"),]), "") == errFancy(0, fancy(ErrorFail("x")))  #324 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(err(1, etok("a")), err(2, etok("b"))) == err(2, etok("b"))  #325 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(err(1, etok("a")), errFancy(1, none)) == errFancy(1, none)  #326 (line in Coconut source)
    assert mapParseError((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), errFancy(1, fancy(ErrorCustom(1)))) == errFancy(1, fancy(ErrorCustom(2)))  #327 (line in Coconut source)
    assert setErrorOffset(3, e0) == err(3, etok("a"))  #328 (line in Coconut source)
    parses([((_coconut_op_U2a_U3e)(string("ab\n\tc"), getSourcePos), "ab\n\tcd", SourcePos("", 2, 10), "d"), ((_coconut_op_U2a_U3e)(string("ab"), getOffset), "abc", 2, "c"), ((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(char("a"), setInput("xy")), char("x")), getOffset), "abc", 2, "y"), ((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(setOffset(10), char("a")), getOffset), "abc", 11, "bc"), (getInput, "abc", "abc", "abc")])  #329 (line in Coconut source)
    assert str(SourcePos("f", 1, 2)) == "f:1:2"  #336 (line in Coconut source)
    with pytest.raises(InvalidPosException):  #337 (line in Coconut source)
        mkPos(0)  #338 (line in Coconut source)
    assert attachSourcePos(ident, [1, 4], initialPosState("", "ab\ncd"))[0] == [(1, SourcePos("", 1, 2)), (4, SourcePos("", 2, 2))]  #339 (line in Coconut source)
    assert unIO(parseTest(number, "x")) == ()  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_errors_and_state)  #314 (line in Coconut source)


class CustomErr(_coconut.typing.NamedTuple("CustomErr", [("n", 'int')])):  #345 (line in Coconut source)
    __slots__ = ()  #345 (line in Coconut source)
    _coconut_is_data = True  #345 (line in Coconut source)
    __match_args__ = ('n',)  #345 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #345 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #345 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #345 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #345 (line in Coconut source)
    def __eq__(self, other):  #345 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #345 (line in Coconut source)
    def __hash__(self):  #345 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #345 (line in Coconut source)
    if not TYPE_CHECKING:  #345 (line in Coconut source)
        n: int  #345 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #345 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #345 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #345 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #345 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #345 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #345 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #345 (line in Coconut source)

    def __showErrorComponent__(self) -> str:  #346 (line in Coconut source)
        return "custom thing"  #346 (line in Coconut source)

    def __errorComponentLen__(self) -> int:  #347 (line in Coconut source)
        return self.n  #347 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #347 (line in Coconut source)

@_coconut_tco  #350 (line in Coconut source)
def message(s: T.Any, *errors: T.Any) -> str:  #350 (line in Coconut source)
    return _coconut_tail_call_of(errorBundlePretty)(ParseErrorBundle(fromList(errors), initialPosState("", s)))  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(message)  #350 (line in Coconut source)


def test_error_messages() -> None:  #354 (line in Coconut source)
    x = etok("x")  #355 (line in Coconut source)
    cases = [(message("", err(0, none)), "1:1:\n  |\n1 | <empty line>\n  | ^\nunknown parse error\n"), (message("\tsomething", err(1, (_coconut_op_U3c_U3e)(utok("s"), x))), "1:9:\n  |\n1 |         something\n  |         ^\nunexpected 's'\nexpecting 'x'\n"), (message("abc\x01def\x01ghi", err(4, (_coconut_op_U3c_U3e)(utok("d"), x))), "1:4:\n  |\n1 | abc\x01def\x01ghi\n  |    ^\nunexpected 'd'\nexpecting 'x'\n"), (message("日本\tx", err(3, (_coconut_op_U3c_U3e)(utok("x"), etok("d")))), "1:9:\n  |\n1 | 日本    x\n  |         ^\nunexpected 'x'\nexpecting 'd'\n"), (message(b"\xad" * 8 + b"x", err(8, (_coconut_op_U3c_U3e)(utok(b"x"), etok(b"d")))), "1:1:\n  |\n1 | " + "\xad" * 8 + "x\n  | ^\nunexpected 'x'\nexpecting 'd'\n"), (message("abc\n", err(3, (_coconut_op_U3c_U3e)(utok("\n"), elabel("end of line")))), "1:4:\n  |\n1 | abc\n  |    ^\nunexpected newline\nexpecting end of line\n"), (message("\tfoobar", err(1, (_coconut_op_U3c_U3e)(utoks("foo"), utoks("rar")))), "1:9:\n  |\n1 |         foobar\n  |         ^^^\nunexpected \"rar\"\n"), (message("\tfoobar", errFancy(1, fancy(ErrorCustom(CustomErr(5))))), "1:9:\n  |\n1 |         foobar\n  |         ^^^^^\ncustom thing\n"), (message("foobar\n", err(4, (_coconut_op_U3c_U3e)(utoks("foobar"), etoks("foobar")))), "1:5:\n  |\n1 | foobar\n  |     ^^^\nunexpected \"foobar\"\nexpecting \"foobar\"\n"), (message("", err(3, (_coconut_op_U3c_U3e)(ueof, x))), "1:1:\n  |\n1 | <empty line>\n  | ^\nunexpected end of input\nexpecting 'x'\n"), (message("구구 이면", err(3, (_coconut_op_U3c_U3e)(utok("이"), etok("구")))), "1:6:\n  |\n1 | 구구 이면\n  |      ^^\nunexpected '이'\nexpecting '구'\n"), (message("something\ngood\n", err(2, (_coconut_op_U3c_U3e)(utok("m"), x)), err(10, (_coconut_op_U3c_U3e)(utok("g"), etok("y")))), "1:3:\n  |\n1 | something\n  |   ^\nunexpected 'm'\nexpecting 'x'\n\n2:1:\n  |\n2 | good\n  | ^\nunexpected 'g'\nexpecting 'y'\n"), (parseErrorPretty((_coconut_op_U3c_U3e)(none, err(0, none))), "offset=0:\nunknown parse error\n"), (str(err(0, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(utoks("foo"), etoks("bar")), etoks("baz")))), 'offset=0:\nunexpected "foo"\nexpecting "bar" or "baz"\n'), (parseErrorPretty(errFancy(0, (_coconut_op_U3c_U3e)(fancy(ErrorFail("foo")), fancy(ErrorFail("bar"))))), "offset=0:\nbar\nfoo\n"), (parseErrorTextPretty(errFancy(0, (_coconut_op_U3c_U3e)(none, fancy(ErrorFail("x"))))), "x\n"), (parseErrorTextPretty(FancyError(0, frozenset())), "unknown fancy parse error\n"), (showErrorItem(Tokens("\r\n")), "crlf newline"), (showErrorItem(Tokens("a\tb")), '"a<tab>b"'), (showErrorItem(Tokens(" ")), "space"), (parseErrorTextPretty(err(0, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(elabel("a"), elabel("b")), elabel("c")))), "expecting a, b, or c\n")]  #356 (line in Coconut source)
    assert [actual for actual, _ in cases] == [expected for _, expected in cases]  #382 (line in Coconut source)
# the prefix of the line is still known when a second error is on it
    assert message("ab cd", err(1, utok("b")), err(4, utok("d"))).count("1 | ab cd") == 2  #384 (line in Coconut source)
    assert shown(between(char("["), char("]"), sepBy(number, char(","))), "[1,x]", "input") == ("input:1:4:\n  |\n1 | [1,x]\n  |    ^\nunexpected 'x'\nexpecting integer\n")  #385 (line in Coconut source)
    assert (errorBundlePrettyForGhcPreProcessors(parse(number, "f.x", "x").x) == "f.x:1:1: unexpected 'x'\n expecting integer")  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_error_messages)  #354 (line in Coconut source)


sc: T.Any = L.space(takeWhile1P(nothing, (lambda c: c in " \t")), empty, empty)  #394 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #394 (line in Coconut source)
scn: T.Any = L.space(space1, L.skipLineComment("//"), L.skipBlockComment("/*", "*/"))  #395 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #395 (line in Coconut source)
b: T.Any = _coconut_partial(L.symbol, sc)  #396 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #396 (line in Coconut source)


@_coconut_tco  #399 (line in Coconut source)
def ii(ordering: T.Any, reference: int, actual: int) -> T.Any:  #399 (line in Coconut source)
    return _coconut_tail_call_of(fancy)(ErrorIndentation(ordering, reference, actual))  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ii)  #399 (line in Coconut source)


def test_lexer() -> None:  #403 (line in Coconut source)
    parses([((_coconut_op_U2a_U3e)(scn, takeRest), " // x\n /* y \n*/z", "z", ""), ((_coconut_op_U2a_U3e)(L.skipBlockCommentNested("(*", "*)"), takeRest), "(* a (* b *) c *)d", "d", ""), (L.symbol_(sc, "SELECT"), "select x", "select", "x"), (L.lexeme(scn, L.decimal), "12 // x\ny", 12, "y"), (L.binary, "1012", 5, "2"), (L.octal, "178", 15, "8"), (L.hexadecimal, "fFg", 255, "g"), (L.scientific, "12", Decimal(12), ""), (L.scientific, "12.50e-3", Decimal("12.50e-3"), ""), (L.scientific, "12.err", Decimal(12), ".err"), (L.scientific, "12.5err", Decimal("12.5"), "err"), (L.float, "123e3", 123e3, ""), (L.float, "123E+3", 123e3, ""), (L.float, "1.5e-3x", 1.5e-3, "x"), (L.signed(hidden(space), L.decimal), "- 123", -123, ""), (L.signed(hidden(space), L.decimal), "+123", 123, ""), (L.signed(space, L.float), "-1.5", -1.5, ""), (L.charLiteral, "\\1114111\\&x", chr(1114111), "\\&x"), (L.charLiteral, "\\n", "\n", ""), (L.charLiteral, "ab", "a", "b"), ((_coconut_op_U2a_U3e)(char('"'), manyTill(L.charLiteral, char('"'))), '"a\\"b"', ["a", '"', "b"], "")])  #404 (line in Coconut source)
    fails([(L.decimal, "a", err(0, (_coconut_op_U3c_U3e)(utok("a"), elabel("integer"))), "a"), (L.hexadecimal, "", err(0, (_coconut_op_U3c_U3e)(ueof, elabel("hexadecimal integer"))), ""), (L.scientific, "", err(0, (_coconut_op_U3c_U3e)(ueof, elabel("digit"))), ""), ((_coconut_op_U3c_U2a)(L.scientific, empty), "1.5", err(3, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(etok("E"), etok("e")), elabel("digit"))), ""), (L.float, "12", err(2, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(ueof, etok(".")), etok("E")), etok("e")), elabel("digit"))), ""), (L.charLiteral, "\\", err(0, (_coconut_op_U3c_U3e)(utok("\\"), elabel("literal character"))), "\\"), (L.signed(hidden(space), L.decimal), " 1", err(0, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(utok(" "), etok("+")), etok("-")), elabel("integer"))), " 1")])  #427 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lexer)  #403 (line in Coconut source)


def test_indentation() -> None:  #443 (line in Coconut source)
    items = lambda name: (lambda xs: asParsec(pure((name, xs))))  #444 (line in Coconut source)
    level_c = L.indentBlock(scn, (_coconut_op_U3c_U24)(L.IndentNone("c"), b("c")))  #445 (line in Coconut source)
    level_b = L.indentBlock(scn, (_coconut_op_U3c_U24)(L.IndentSome(nothing, items("b"), level_c), b("b")))  #446 (line in Coconut source)
    level_a = L.indentBlock(scn, (_coconut_op_U3c_U24)(L.IndentMany(nothing, items("a"), level_b), b("a")))  #447 (line in Coconut source)
    at_5: T.Any = L.indentBlock(scn, (_coconut_op_U3c_U24)(L.IndentSome(Just(5), items("a"), b("b")), b("a")))  #448 (line in Coconut source)
    flat: T.Any = L.indentBlock(scn, (_coconut_op_U3c_U24)(L.IndentMany(nothing, items("a"), b("b")), b("a")))  #449 (line in Coconut source)
    fold: T.Any = L.lineFold(scn, lambda inside: (_coconut_op_U3c_U2a)(sepBy1(char("w"), try_(inside)), scn))  #450 (line in Coconut source)
    parses([((_coconut_op_U3c_U2a)(level_a, eof), "a\n  b\n    c\n  b\n    c\n    c", ("a", [("b", ["c",]), ("b", ["c", "c"])]), ""), (flat, "a\n b\n ", ("a", ["b",]), ""), (flat, "a\n // nothing\n", ("a", []), ""), (flat, "a  ", ("a", []), ""), (many(flat), "a\n b\na\n", [("a", ["b",]), ("a", [])], ""), (at_5, "a\n    b\n    b\nc", ("a", ["b", "b"]), "c"), (fold, "w w\n  w\nw", ["w",] * 3, "w"), (L.nonIndented(scn, char("a")), "\n\na", "a", ""), (L.indentGuard(scn, gt, 2), "\n   a", 4, "a")])  #451 (line in Coconut source)
    fails([(at_5, "a\n  b\n", errFancy(4, ii(eq, 5, 3)), "b\n"), ((_coconut_op_U3c_U2a)(level_a, eof), "a\n  b\n  c", errFancy(8, ii(gt, 3, 3)), "c"), ((_coconut_op_U3c_U2a)(level_a, eof), "a\n  b\n   c\n b\n", errFancy(12, ii(eq, 3, 2)), "b\n"), ((_coconut_op_U3c_U2a)(level_a, eof), "a\nb", err(2, (_coconut_op_U3c_U3e)(utok("b"), eeof)), "b"), (L.nonIndented(scn, char("a")), " a", errFancy(1, ii(eq, 1, 2)), "a")])  #462 (line in Coconut source)
    assert shown(L.nonIndented(scn, char("a")), " a").endswith("incorrect indentation (got 2, should be equal to 1)\n")  #469 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_indentation)  #443 (line in Coconut source)


def test_bytes_and_other_tokens() -> None:  #472 (line in Coconut source)
    parses([((_coconut_op_U2a_U3e)(B.string(b"ab"), B.digitChar), b"ab1c", 49, b"c"), (B.char_(65), b"a", 97, b""), (B.string_(b"AB"), b"aBc", b"aB", b"c"), ((_coconut_op_U2a_U3e)(B.hspace, B.eol), b" \r\n", b"\r\n", b""), ((_coconut_op_U2a_U3e)(BL.symbol(B.space, b"x"), BL.signed(B.space, BL.float)), b"x -1.5e1", -15.0, b""), (BL.hexadecimal, b"ff", 255, b""), (BL.scientific, b"12.5E+1", Decimal("12.5e1"), b""), (Bin.word16be, b"\x01\x02\x03", 258, b"\x03"), (Bin.word16le, b"\x01\x02\x03", 513, b"\x03"), (Bin.int8, b"\xff", -1, b""), (count(2, Bin.int32le), b"\1\0\0\0\xfe\xff\xff\xff", [1, -2], b"")])  #473 (line in Coconut source)
    assert shown(B.char(10), b"abc") == "1:1:\n  |\n1 | abc\n  | ^\nunexpected 'a'\nexpecting newline\n"  #486 (line in Coconut source)
    assert prs(Bin.word32be, b"\1") == err(1, (_coconut_op_U3c_U3e)(ueof, elabel("big-endian 32 bit word")))  #487 (line in Coconut source)

    words = [Word("let", 1), Word("x", 5), Word("=", 7)]  #489 (line in Coconut source)
    name = satisfy(((lambda _: _.text.isalpha()) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _.text.isalpha())))  #490 (line in Coconut source)
    parses([((_coconut_op_U2a_U3e)(single(words[0]), name), words, words[1], words[2:]),])  #491 (line in Coconut source)
    assert shown((_coconut_op_U2a_U3e)(many(name), eof), words) == "3:7:\nunexpected =\nexpecting end of input\n"  #492 (line in Coconut source)
    assert shown((_coconut_op_U2a_U3e)(many(name), name), words[:2]) == "3:5:\nunexpected end of input\n"  #493 (line in Coconut source)
    assert prs((_coconut_op_U3c_U24_U3e)(sum, many(single(1))), [1, 1, 1, 2]) == 3  #494 (line in Coconut source)
    assert shown(single(1), [2,]) == "1:1:\nunexpected 2\nexpecting 1\n"  #495 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bytes_and_other_tokens)  #472 (line in Coconut source)


class Word(_coconut.typing.NamedTuple("Word", [("text", 'str'), ("column", 'int')])):  #498 (line in Coconut source)
    __slots__ = ()  #498 (line in Coconut source)
    _coconut_is_data = True  #498 (line in Coconut source)
    __match_args__ = ('text', 'column')  #498 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #498 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #498 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #498 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #498 (line in Coconut source)
    def __eq__(self, other):  #498 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #498 (line in Coconut source)
    def __hash__(self):  #498 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #498 (line in Coconut source)
    if not TYPE_CHECKING:  #498 (line in Coconut source)
        text: str  #498 (line in Coconut source)
        column: int  #498 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #498 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #498 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #498 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #498 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #498 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text, column,) = _coconut.data_field_getters(2)  #498 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #498 (line in Coconut source)

    def __str__(self) -> str:  #499 (line in Coconut source)
        return self.text  #499 (line in Coconut source)

    @_coconut_tco  #500 (line in Coconut source)
    def __sourcePos__(self) -> SourcePos:  #500 (line in Coconut source)
        return _coconut_tail_call_of(SourcePos)("", 3, self.column)  #500 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text', 'column'))  #500 (line in Coconut source)

def test_debug(capsys: T.Any) -> None:  #503 (line in Coconut source)
    cases = [(dbg("char", char("a")), "ab", "char> IN: \"ab\"\nchar> MATCH (COK): 'a'\nchar> VALUE: \"a\"\nchar> HINTS: []\n\n"), (dbg("a or b", optional((_coconut_op_U3c_U7c_U3e)(char("a"), char("b")))), "", "a or b> IN: <EMPTY>\na or b> MATCH (EOK): <EMPTY>\na or b> VALUE: Nothing\na or b> HINTS: ['a','b']\n\n"), (dbg("chars", (_coconut_op_U2a_U3e)(char("a"), char("c"))), "abc", "chars> IN: \"abc\"\nchars> MATCH (CERR): 'a'\nchars> ERROR:\nchars> offset=1:\nchars> unexpected 'b'\nchars> expecting 'c'\n\n"), (dbg_("p", asParsec(pure(1))), "x", "p> IN: 'x'\np> MATCH (EOK): <EMPTY>\np> VALUE: NOT SHOWN\np> HINTS: []\n\n")]  #504 (line in Coconut source)
    assert [(parse(p, "", s), capsys.readouterr().err)[1] for p, s, _ in cases] == [e for _, _, e in cases]  #510 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_debug)  #503 (line in Coconut source)


def test_do_notation_and_transformers() -> None:  #513 (line in Coconut source)
    @do  #514 (line in Coconut source)
    async def pair() -> Parsec[(_coconut.typing.Tuple[int, str])]:  #515 (line in Coconut source)
        n = await L.lexeme(space, L.decimal)  #516 (line in Coconut source)
        name = await some(letterChar)  #517 (line in Coconut source)
        return pure((n, "".join(name)))  #518 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(pair, None, {"Parsec": lambda: Parsec, "_coconut": lambda: _coconut, "int": lambda: int, "str": lambda: str})  #514 (line in Coconut source)


    assert parseMaybe(pair(), "12 abc") == Just((12, "abc"))  #520 (line in Coconut source)
    assert parseMaybe(pair(), "12 abc!") == nothing  #521 (line in Coconut source)
# a transformer over the parser, whose many comes from <|>
    counted = many_of(lift(char("x")).__bind__(lambda x: (_coconut_op_U24_U3e)(modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), x)))  #523 (line in Coconut source)
    assert prs(runStateT(counted, 0), "xxxy") == (["x",] * 3, 3)  #524 (line in Coconut source)
# (MaybeT's <|> only catches its own failures, not the parser's)
    assert parseMaybe(runMaybeT(many_of(lift(char("x")))), "xx") == nothing  #526 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_do_notation_and_transformers)  #513 (line in Coconut source)
