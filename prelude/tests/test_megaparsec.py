#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd27168aa

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_megaparsec.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Text.Megaparsec, most of them from the megaparsec package's own test suite."""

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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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

import pytest  #5 (line in Coconut source)

from prelude import Just  #7 (line in Coconut source)
from prelude import nothing  #7 (line in Coconut source)
from prelude import Left  #7 (line in Coconut source)
from prelude import Right  #7 (line in Coconut source)
from prelude import eq  #7 (line in Coconut source)
from prelude import gt  #7 (line in Coconut source)
from prelude import fmap  #7 (line in Coconut source)
from prelude import pure  #7 (line in Coconut source)
from prelude import mempty  #7 (line in Coconut source)
from prelude import do  #7 (line in Coconut source)
from prelude import read  #7 (line in Coconut source)
from prelude import unIO  #7 (line in Coconut source)
from prelude import _coconut_op_U3c_U7c_U3e  #7 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #7 (line in Coconut source)
from prelude import _coconut_op_U3c_U2a  #7 (line in Coconut source)
from prelude import _coconut_op_U2a_U3e  #7 (line in Coconut source)
from prelude import _coconut_op_U3c_U24_U3e  #7 (line in Coconut source)
from prelude import _coconut_op_U3c_U24  #7 (line in Coconut source)
from prelude import _coconut_op_U24_U3e  #7 (line in Coconut source)
from prelude.base.classes import empty  #17 (line in Coconut source)
from prelude.base.classes import void  #17 (line in Coconut source)
from prelude.base.classes import fail  #17 (line in Coconut source)
from prelude.base.classes import lift  #17 (line in Coconut source)
from prelude.base.foldable import asum  #18 (line in Coconut source)
from prelude.base.foldable import toList  #18 (line in Coconut source)
from prelude.Data.Char import generalCategory  #19 (line in Coconut source)
from prelude.Data.List.NonEmpty import fromList  #20 (line in Coconut source)
from prelude.Control.Monad.State import modify  #21 (line in Coconut source)
from prelude.Control.Monad.State import runStateT  #21 (line in Coconut source)
from prelude.Control.Monad.Trans.Maybe import runMaybeT  #22 (line in Coconut source)
from prelude.Control.Monad.Combinators import many as many_of  #23 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Text.Megaparsec")  # NOQA (every name)  #24 (line in Coconut source)
from prelude.Text.Megaparsec import *  # NOQA (every name)  #24 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (every name)  #24 (line in Coconut source)
from prelude.Text.Megaparsec import _coconut_op_U3c_U3f_U3e  #25 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Text.Megaparsec.Char")  # NOQA (every name)  #26 (line in Coconut source)
from prelude.Text.Megaparsec.Char import *  # NOQA (every name)  #26 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (every name)  #26 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #27 (line in Coconut source)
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

sci = _coconut_complex_partial(read, {1: Scientific}, 2, ())  #40 (line in Coconut source)


def prs(p: T.Any, s: T.Any) -> T.Any:  #43 (line in Coconut source)
    """The result of a parser, or its only error."""  #44 (line in Coconut source)
    _coconut_case_match_to_0 = parse(p, "", s)  #45 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #46 (line in Coconut source)
    if TYPE_CHECKING:  #46 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #46 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #46 (line in Coconut source)
        x = _coconut.unmatched  #46 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #46 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #46 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #46 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #46 (line in Coconut source)
            _coconut_case_match_check_0 = True  #46 (line in Coconut source)
    if _coconut_case_match_check_0:  #46 (line in Coconut source)
        x = _coconut_match_set_name_x  #46 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #46 (line in Coconut source)
        return x  #46 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #47 (line in Coconut source)
        if TYPE_CHECKING:  #47 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #47 (line in Coconut source)
            _coconut_match_set_name_bundle = _coconut.unmatched  #47 (line in Coconut source)
            bundle = _coconut.unmatched  #47 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #47 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #47 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #47 (line in Coconut source)
                _coconut_match_set_name_bundle = _coconut_match_temp_1[0]  #47 (line in Coconut source)
                _coconut_case_match_check_0 = True  #47 (line in Coconut source)
        if _coconut_case_match_check_0:  #47 (line in Coconut source)
            bundle = _coconut_match_set_name_bundle  #47 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #47 (line in Coconut source)
            return bundle.bundleErrors.head  #47 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #45 (line in Coconut source)
        if TYPE_CHECKING:  #45 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #45 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #45 (line in Coconut source)
                _coconut.match_already_handled()  #45 (line in Coconut source)
            else:  #45 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #45 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #45 (line in Coconut source)

    raise _coconut_MatchError('return match parse(p, "", s):', _coconut_case_match_to_0)  #45 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(prs)  #43 (line in Coconut source)


def rest(p: T.Any, s: T.Any) -> T.Any:  #50 (line in Coconut source)
    return runParser_(p, initialState("", s))[0].stateInput  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rest)  #50 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def shown(p: T.Any, s: T.Any, name: str="") -> str:  #53 (line in Coconut source)
    """The message of a parser's error."""  #54 (line in Coconut source)
    _coconut_case_match_to_1 = parse(p, name, s)  #55 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #56 (line in Coconut source)
    if TYPE_CHECKING:  #56 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #56 (line in Coconut source)
        _coconut_match_set_name_bundle = _coconut.unmatched  #56 (line in Coconut source)
        bundle = _coconut.unmatched  #56 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #56 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #56 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #56 (line in Coconut source)
            _coconut_match_set_name_bundle = _coconut_match_temp_2[0]  #56 (line in Coconut source)
            _coconut_case_match_check_1 = True  #56 (line in Coconut source)
    if _coconut_case_match_check_1:  #56 (line in Coconut source)
        bundle = _coconut_match_set_name_bundle  #56 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #56 (line in Coconut source)
        return _coconut_tail_call_of(str)(bundle)  #56 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #57 (line in Coconut source)
        if TYPE_CHECKING:  #57 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #57 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #57 (line in Coconut source)
            x = _coconut.unmatched  #57 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #57 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #57 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #57 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3[0]  #57 (line in Coconut source)
                _coconut_case_match_check_1 = True  #57 (line in Coconut source)
        if _coconut_case_match_check_1:  #57 (line in Coconut source)
            x = _coconut_match_set_name_x  #57 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #57 (line in Coconut source)
            return f"parsed: {x!r}"  #57 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #55 (line in Coconut source)
        if TYPE_CHECKING:  #55 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #55 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #55 (line in Coconut source)
                _coconut.match_already_handled()  #55 (line in Coconut source)
            else:  #55 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #55 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #55 (line in Coconut source)

    raise _coconut_MatchError('return match parse(p, name, s):', _coconut_case_match_to_1)  #55 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(shown)  #53 (line in Coconut source)


def fails(cases: T.Any) -> None:  #60 (line in Coconut source)
    """Checks the error of each (parser, input, error, rest of the input)."""  #61 (line in Coconut source)
    assert [(prs(p, s), rest(p, s)) for p, s, _, _ in cases] == [  #62 (line in Coconut source)
        (e, left) for _, _, e, left in cases]  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fails)  #60 (line in Coconut source)


def parses(cases: T.Any) -> None:  #67 (line in Coconut source)
    """Checks the result of each (parser, input, result, rest of the input)."""  #68 (line in Coconut source)
    assert [(prs(p, s), rest(p, s)) for p, s, _, _ in cases] == [  #69 (line in Coconut source)
        (x, left) for _, _, x, left in cases]  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parses)  #67 (line in Coconut source)


a_or_ba: T.Any = (_coconut_op_U3c_U7c_U3e)(char("a"), ((_coconut_op_U2a_U3e)(char("b"), char("a"))))  #74 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #74 (line in Coconut source)
a_empty: T.Any = try_((_coconut_op_U2a_U3e)(char("a"), empty))  #75 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #75 (line in Coconut source)


def test_alternatives() -> None:  #78 (line in Coconut source)
    parses([  #79 (line in Coconut source)
        ((_coconut_op_U3c_U7c_U3e)(empty, pure(1)), "", 1, ""),  #80 (line in Coconut source)
        ((_coconut_op_U3c_U7c_U3e)(chunk("ab"), chunk("abc")), "abcd", "ab", "cd"),  #81 (line in Coconut source)
        ((_coconut_op_U3c_U7c_U3e)(chunk("abd"), chunk("abc")), "abcd", "abc", "d"),  #82 (line in Coconut source)
        (a_or_ba, "a", "a", ""),  #83 (line in Coconut source)
        (a_or_ba, "ba", "a", "")])  #84 (line in Coconut source)
    fails([  #86 (line in Coconut source)
        (empty, "", err(0, none), ""),  #87 (line in Coconut source)
        ((_coconut_op_U3c_U7c_U3e)(  #88 (line in Coconut source)
            string("foo"), string("ba")),  #89 (line in Coconut source)
            "bcd",  #90 (line in Coconut source)
            err(0, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(etoks("foo"), etoks("ba")), utoks("bcd"))),  #91 (line in Coconut source)
            "bcd"), ((_coconut_op_U3c_U7c_U3e)(  #92 (line in Coconut source)
            string("foo"), string("ba")),  #95 (line in Coconut source)
            "",  #96 (line in Coconut source)
            err(0, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(etoks("foo"), etoks("ba")), ueof)),  #97 (line in Coconut source)
            ""),  #98 (line in Coconut source)
        (a_or_ba, "bc", err(1, (_coconut_op_U3c_U3e)(utok("c"), etok("a"))), "c"),  #100 (line in Coconut source)
        (a_or_ba, "cb", err(0, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(utok("c"), etok("a")), etok("b"))), "cb"),  #101 (line in Coconut source)
        (a_or_ba, "", err(0, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(ueof, etok("a")), etok("b"))), ""), (  #102 (line in Coconut source)
            (_coconut_op_U2a_U3e)(((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(a_empty, void(char("b"))), pure(()))), char("d")),  #104 (line in Coconut source)
            "aaa",  #105 (line in Coconut source)
            err(0, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(utok("a"), etok("d")), etok("b"))),  #106 (line in Coconut source)
            "aaa"), ((_coconut_op_U2a_U3e)(((_coconut_op_U3c_U7c_U3e)(  #107 (line in Coconut source)
            a_empty, ((_coconut_op_U3c_U7c_U3e)(void(char("b")), pure(()))))), char("d")),  #110 (line in Coconut source)
            "aaa",  #111 (line in Coconut source)
            err(0, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(utok("a"), etok("d")), etok("b"))),  #112 (line in Coconut source)
            "aaa"), ((_coconut_op_U3c_U7c_U3e)(  #113 (line in Coconut source)
            try_((_coconut_op_U2a_U3e)(char("a"), char("b"))), char("c")),  #116 (line in Coconut source)
            "ad",  #117 (line in Coconut source)
            err(0, (_coconut_op_U3c_U3e)(utok("a"), etok("c"))),  #118 (line in Coconut source)
            "ad"), ((_coconut_op_U3c_U7c_U3e)(  #119 (line in Coconut source)
            try_((_coconut_op_U2a_U3e)(char("a"), char("b"))), try_((_coconut_op_U2a_U3e)(char("a"), char("c")))),  #122 (line in Coconut source)
            "ad",  #123 (line in Coconut source)
            err(1, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(utok("d"), etok("b")), etok("c"))),  #124 (line in Coconut source)
            "ad"), ((_coconut_op_U3c_U7c_U3e)(  #125 (line in Coconut source)
            try_((_coconut_op_U2a_U3e)(char("a"), char("b"))), try_((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(char("a"), char("d")), char("e")))),  #128 (line in Coconut source)
            "adx",  #129 (line in Coconut source)
            err(2, (_coconut_op_U3c_U3e)(utok("x"), etok("e"))),  #130 (line in Coconut source)
            "adx")])  #131 (line in Coconut source)
    ps: T.Any = [empty, string(">>>"), empty, pure("foo")]  #134 (line in Coconut source)
    assert (  #135 (line in Coconut source)
        prs((_coconut_op_U3c_U3f_U3e)(asum(ps), "bar"), ">>") == prs((_coconut_op_U3c_U3f_U3e)(reduce((_coconut_op_U3c_U7c_U3e), ps), "bar"), ">>") == "foo")  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_alternatives)  #78 (line in Coconut source)


def test_many() -> None:  #140 (line in Coconut source)
    parses([  #141 (line in Coconut source)
        (many(char("a")), "aaabc", ["a",] * 3, "bc"),  #142 (line in Coconut source)
        (many(char("d")), "aaabc", [], "aaabc"),  #143 (line in Coconut source)
        (many(char("a")), "", [], ""),  #144 (line in Coconut source)
        (some(char("a")), "aab", ["a", "a"], "b"),  #145 (line in Coconut source)
        ((_coconut_op_U3c_U2a)(optional(char("a")), char("b")), "ab", Just("a"), ""),  #146 (line in Coconut source)
        ((_coconut_op_U3c_U2a)(optional(char("a")), char("b")), "b", nothing, "")])  #147 (line in Coconut source)
    fails([  #149 (line in Coconut source)
        ((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(  #150 (line in Coconut source)
            many(char("a")), many(char("b"))), eof),  #151 (line in Coconut source)
            "c",  #152 (line in Coconut source)
            err(0, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(utok("c"), etok("a")), etok("b")), eeof)),  #153 (line in Coconut source)
            "c"),  #154 (line in Coconut source)
        (some(char("d")), "aag", err(0, (_coconut_op_U3c_U3e)(utok("a"), etok("d"))), "aag"),  #156 (line in Coconut source)
        (some(char("d")), "", err(0, (_coconut_op_U3c_U3e)(ueof, etok("d"))), ""),  #157 (line in Coconut source)
        (asParsec(fail("no")), "x", errFancy(0, fancy(ErrorFail("no"))), "x")])  #158 (line in Coconut source)
    with pytest.raises(ValueError):  #160 (line in Coconut source)
        parse(many(space), "", "a")  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_many)  #140 (line in Coconut source)


def test_label_and_hidden() -> None:  #164 (line in Coconut source)
    fails([  #165 (line in Coconut source)
        ((_coconut_op_U3c_U2a)(label("L", char("a")), empty), "a", err(1, none), ""),  #166 (line in Coconut source)
        ((_coconut_op_U3c_U2a)(label("L", many(char("a"))), empty), "a", err(1, etok("a")), ""),  #167 (line in Coconut source)
        (label("L", (_coconut_op_U2a_U3e)(char("a"), char("b"))), "ac", err(1, (_coconut_op_U3c_U3e)(utok("c"), etok("b"))), "c"),  #168 (line in Coconut source)
        ((_coconut_op_U3c_U2a)(label("L", asParsec(pure("a"))), empty), "", err(0, none), ""),  #169 (line in Coconut source)
        ((_coconut_op_U3c_U2a)(label("L", many(char("a"))), empty), "", err(0, elabel("L")), ""),  #170 (line in Coconut source)
        (label("L", empty), "", err(0, elabel("L")), ""),  #171 (line in Coconut source)
        ((_coconut_op_U3c_U2a)(  #172 (line in Coconut source)
            label("L", (_coconut_op_U2a_U3e)(optional(char("a")), optional(char("b")))), empty),  #173 (line in Coconut source)
            "",  #174 (line in Coconut source)
            err(0, elabel("L")),  #175 (line in Coconut source)
            ""), ((_coconut_op_U3c_U2a)(  #176 (line in Coconut source)
        hidden(char("a")), empty), "a", err(1, none), ""),  #178 (line in Coconut source)
        ((_coconut_op_U3c_U2a)(hidden(many(char("a"))), empty), "a", err(1, none), ""),  #179 (line in Coconut source)
        (hidden((_coconut_op_U2a_U3e)(char("a"), char("b"))), "ac", err(1, (_coconut_op_U3c_U3e)(utok("c"), etok("b"))), "c"),  #180 (line in Coconut source)
        ((_coconut_op_U3c_U2a)(hidden(many(char("a"))), empty), "", err(0, none), ""),  #181 (line in Coconut source)
        (hidden(empty), "", err(0, none), "")])  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_label_and_hidden)  #164 (line in Coconut source)


def test_try_and_lookahead() -> None:  #186 (line in Coconut source)
    set_tab_width = updateParserState(  #187 (line in Coconut source)
        lambda st: st._replace(statePosState=st.statePosState._replace(pstateTabWidth=3)))  #188 (line in Coconut source)
    get_tab_width = (fmap)(((lambda _coconut_obj: _coconut_obj.statePosState.pstateTabWidth) if TYPE_CHECKING else _coconut.operator.attrgetter("statePosState.pstateTabWidth")), getParserState)  #190 (line in Coconut source)
    parses([  #191 (line in Coconut source)
        (try_(char("a")), "a", "a", ""),  #192 (line in Coconut source)
        ((_coconut_op_U2a_U3e)(lookAhead((_coconut_op_U2a_U3e)(set_tab_width, char("a"))), get_tab_width), "a", 8, "a"),  #193 (line in Coconut source)
        ((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(set_tab_width, char("a")), get_tab_width), "a", 3, ""),  #194 (line in Coconut source)
        (notFollowedBy((_coconut_op_U2a_U3e)(char("a"), char("b"))), "ac", (), "ac"),  #195 (line in Coconut source)
        (notFollowedBy(char("a")), "", (), ""),  #196 (line in Coconut source)
        (atEnd, "", True, ""),  #197 (line in Coconut source)
        (atEnd, "x", False, "x")])  #198 (line in Coconut source)
    fails([  #200 (line in Coconut source)
        (try_((_coconut_op_U2a_U3e)(char("a"), char("b"))), "ac", err(1, (_coconut_op_U3c_U3e)(utok("c"), etok("b"))), "ac"),  #201 (line in Coconut source)
        ((_coconut_op_U3c_U2a)(optional(try_((_coconut_op_U2a_U3e)(char("a"), char("b")))), empty), "ac", err(0, none), "ac"),  #202 (line in Coconut source)
        ((_coconut_op_U3c_U2a)(lookAhead(many(char("a"))), empty), "a", err(0, none), "a"),  #203 (line in Coconut source)
        (lookAhead((_coconut_op_U2a_U3e)(char("a"), char("b"))), "ac", err(1, (_coconut_op_U3c_U3e)(utok("c"), etok("b"))), "c"),  #204 (line in Coconut source)
        (notFollowedBy(char("a")), "a", err(0, utok("a")), "a"),  #205 (line in Coconut source)
        (notFollowedBy(many(char("a"))), "", err(0, ueof), ""),  #206 (line in Coconut source)
        ((_coconut_op_U3c_U2a)(  #207 (line in Coconut source)
            notFollowedBy((_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(char("b"), many(char("a"))), char("a"))), empty),  #208 (line in Coconut source)
            "bb",  #209 (line in Coconut source)
            err(0, none),  #210 (line in Coconut source)
            "bb")])  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_try_and_lookahead)  #186 (line in Coconut source)


def test_recovery() -> None:  #216 (line in Coconut source)
    ab = (_coconut_op_U3c_U24_U3e)(Right, ((_coconut_op_U3c_U2a)(char("a"), char("b"))))  #217 (line in Coconut source)
    a_bs_b = (_coconut_op_U3c_U24_U3e)(Right, ((_coconut_op_U3c_U2a)((_coconut_op_U3c_U2a)(char("a"), many(char("b"))), char("b"))))  #218 (line in Coconut source)
    failure_ = err(1, (_coconut_op_U3c_U3e)(utok("c"), etok("b")))  #219 (line in Coconut source)
    parses([  #220 (line in Coconut source)
        (withRecovery(const(pure(nothing)), (_coconut_op_U3c_U24_U3e)(Just, char("a"))), "abc", Just("a"), "bc"),  #221 (line in Coconut source)
        (withRecovery(lambda e: (_coconut_op_U3c_U24)(Left(e), string("cx")), ab), "acx", Left(failure_), ""),  #222 (line in Coconut source)
        (withRecovery(_coconut_base_compose(Left, (pure, 0, False)), ab), "acx", Left(failure_), "cx"), (  #223 (line in Coconut source)
            withRecovery(lambda e: (_coconut_op_U3c_U24)(Left(e), string("ax")), empty),  #225 (line in Coconut source)
            "ax",  #226 (line in Coconut source)
            Left(err(0, none)),  #227 (line in Coconut source)
            ""),  #228 (line in Coconut source)
        (observing(char("a")), "ab", Right("a"), "b"),  #230 (line in Coconut source)
        (observing((_coconut_op_U2a_U3e)(char("a"), char("b"))), "acx", Left(failure_), "cx"),  #231 (line in Coconut source)
        (observing(empty), "x", Left(err(0, none)), "x")])  #232 (line in Coconut source)
    fails([  #234 (line in Coconut source)
        ((_coconut_op_U3c_U2a)(  #235 (line in Coconut source)
            withRecovery(lambda e: (_coconut_op_U3c_U24)(Left(e), string("cx")), a_bs_b), empty),  #236 (line in Coconut source)
            "acx",  #237 (line in Coconut source)
            err(3, none),  #238 (line in Coconut source)
            ""),  #239 (line in Coconut source)
        (withRecovery(lambda e: (_coconut_op_U3c_U2a)((_coconut_op_U3c_U24)(Left(e), char("c")), empty), ab), "acx", failure_, "cx"),  #241 (line in Coconut source)
        ((_coconut_op_U3c_U2a)(withRecovery(_coconut_base_compose(Left, (pure, 0, False)), a_bs_b), empty), "acx", err(1, etok("b")), "cx"),  #242 (line in Coconut source)
        (withRecovery(lambda e: (_coconut_op_U3c_U24)(Left(e), empty), ab), "acx", failure_, "cx"), (  #243 (line in Coconut source)
            withRecovery(lambda e: (_coconut_op_U3c_U2a)((_coconut_op_U3c_U2a)((_coconut_op_U3c_U24)(Left(e), char("a")), char("b")), empty), empty),  #245 (line in Coconut source)
            "ax",  #246 (line in Coconut source)
            err(0, none),  #247 (line in Coconut source)
            "ax"), ((_coconut_op_U3c_U2a)(  #248 (line in Coconut source)
            withRecovery(_coconut_base_compose(Left, (pure, 0, False)), (_coconut_op_U3c_U2a)(many(char("a")), empty)), empty),  #251 (line in Coconut source)
            "bx",  #252 (line in Coconut source)
            err(0, etok("a")),  #253 (line in Coconut source)
            "bx"), ((_coconut_op_U2a_U3e)(  #254 (line in Coconut source)
        observing((_coconut_op_U2a_U3e)(char("a"), char("b"))), empty), "acx", err(1, none), "cx"),  #256 (line in Coconut source)
        ((_coconut_op_U3c_U2a)(observing(char("a")), empty), "bx", err(0, etok("a")), "bx")])  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_recovery)  #216 (line in Coconut source)


@pytest.mark.parametrize("a", range(5))  #261 (line in Coconut source)
@pytest.mark.parametrize("b", range(5))  #262 (line in Coconut source)
@pytest.mark.parametrize("c", range(5))  #263 (line in Coconut source)
@_coconut_lazy_annotated  #264 (line in Coconut source)
def test_complex_recovery(a: int, b: int, c: int) -> None:  #264 (line in Coconut source)
    group = _coconut_base_compose(char, (_coconut_complex_partial(count_, {0: 1, 1: 3}, 3, ()), 0, False))  #265 (line in Coconut source)
    p: T.Any = withRecovery(lambda e: (_coconut_op_U3c_U24)(Left(e), group("b")), (_coconut_op_U3c_U24_U3e)(Right, group("a"))).__bind__(  #266 (line in Coconut source)
        lambda x: group("c").__fmap__(  #267 (line in Coconut source)
            lambda y: Right("".join(x.x + y)) if (isinstance)(x, Right) else x))  #268 (line in Coconut source)
    s = "a" * a + "b" * b + "c" * c  #271 (line in Coconut source)
    ma = etok("a") if a < 3 else none  #272 (line in Coconut source)
    expected = (  #273 (line in Coconut source)
        err(0, (_coconut_op_U3c_U3e)(ueof, etok("a"))) if a == b == c == 0  #274 (line in Coconut source)
        else err(0, (_coconut_op_U3c_U3e)(utok("c"), etok("a"))) if a == b == 0  #275 (line in Coconut source)
        else err(3, (_coconut_op_U3c_U3e)(utok("b"), etok("c"))) if a == 0 and b > 3  #276 (line in Coconut source)
        else err(b, (_coconut_op_U3c_U3e)(ueof, etok("c"))) if a == c == 0  #277 (line in Coconut source)
        else err(b + 3, (_coconut_op_U3c_U3e)(utok("c"), eeof)) if a == 0 and c > 3  #278 (line in Coconut source)
        else Left(err(0, (_coconut_op_U3c_U3e)(utok("b"), etok("a")))) if a == 0  #279 (line in Coconut source)
        else err(3, (_coconut_op_U3c_U3e)(utok("a"), etok("c"))) if a > 3  #280 (line in Coconut source)
        else err(a, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(ueof, etok("c")), ma)) if b == c == 0  #281 (line in Coconut source)
        else err(a + 3, (_coconut_op_U3c_U3e)(utok("c"), eeof)) if b == 0 and c > 3  #282 (line in Coconut source)
        else Right(s) if b == 0  #283 (line in Coconut source)
        else err(a, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(utok("b"), etok("c")), ma)))  #284 (line in Coconut source)
    assert prs((_coconut_op_U3c_U2a)(p, eof), s) == expected  #286 (line in Coconut source)



def test_tokens() -> None:  #289 (line in Coconut source)
    @_coconut_tco  #290 (line in Coconut source)
    def _coconut_lambda_0(x):  #290 (line in Coconut source)
        if x == "a":  #290 (line in Coconut source)
            return _coconut_tail_call_of(Just)(x)  #290 (line in Coconut source)
        return nothing  #290 (line in Coconut source)

    is_a = _coconut_lambda_0  #290 (line in Coconut source)
    parses([  #291 (line in Coconut source)
        (eof, "", (), ""),  #292 (line in Coconut source)
        (token(is_a, [Tokens("a"),]), "ab", "a", "b"),  #293 (line in Coconut source)
        (chunk("ab"), "abc", "ab", "c"),  #294 (line in Coconut source)
        (chunk(""), "abc", "", "abc"),  #295 (line in Coconut source)
        (string_("AbC"), "aBcd", "aBc", "d"),  #296 (line in Coconut source)
        (char_("E"), "e", "e", ""),  #297 (line in Coconut source)
        (takeWhileP(nothing, (_coconut_complex_partial(_coconut.operator.eq, {1: "a"}, 2, ()))), "aab", "aa", "b"),  #298 (line in Coconut source)
        (takeWhile1P(Just("a"), (_coconut_complex_partial(_coconut.operator.eq, {1: "a"}, 2, ()))), "aab", "aa", "b"),  #299 (line in Coconut source)
        (takeP(nothing, 2), "abc", "ab", "c"),  #300 (line in Coconut source)
        (takeP(nothing, 0), "", "", ""),  #301 (line in Coconut source)
        (takeRest, "abc", "abc", ""),  #302 (line in Coconut source)
        (match_((_coconut_op_U2a_U3e)(char("a"), number)), "a12b", ("a12", 12), "b"),  #303 (line in Coconut source)
        (anySingleBut("a"), "b", "b", ""),  #304 (line in Coconut source)
        (oneOf("abc"), "b", "b", ""),  #305 (line in Coconut source)
        (noneOf("abc"), "d", "d", ""),  #306 (line in Coconut source)
        (eol, "\r\nx", "\r\n", "x"),  #307 (line in Coconut source)
        ((_coconut_op_U2a_U3e)(hspace, takeRest), " \t\nx", "\nx", ""),  #308 (line in Coconut source)
        (charCategory(generalCategory("$")), "$", "$", "")])  #309 (line in Coconut source)
    fails([  #311 (line in Coconut source)
        (eof, "ab", err(0, (_coconut_op_U3c_U3e)(utok("a"), eeof)), "ab"),  #312 (line in Coconut source)
        (token(is_a, [Tokens("a"),]), "b", err(0, (_coconut_op_U3c_U3e)(utok("b"), etok("a"))), "b"),  #313 (line in Coconut source)
        (token(is_a, [Tokens("a"),]), "", err(0, (_coconut_op_U3c_U3e)(ueof, etok("a"))), ""),  #314 (line in Coconut source)
        (chunk("abc"), "abd", err(0, (_coconut_op_U3c_U3e)(utoks("abd"), etoks("abc"))), "abd"),  #315 (line in Coconut source)
        (chunk("abc"), "ab", err(0, (_coconut_op_U3c_U3e)(utoks("ab"), etoks("abc"))), "ab"),  #316 (line in Coconut source)
        (chunk("abc"), "", err(0, (_coconut_op_U3c_U3e)(ueof, etoks("abc"))), ""),  #317 (line in Coconut source)
        ((_coconut_op_U3c_U2a)(takeWhileP(Just("thing"), (_coconut_complex_partial(_coconut.operator.eq, {1: "a"}, 2, ()))), empty), "a", err(1, elabel("thing")), ""), (  #318 (line in Coconut source)
            takeWhile1P(Just("thing"), (_coconut_complex_partial(_coconut.operator.eq, {1: "a"}, 2, ()))),  #320 (line in Coconut source)
            "b",  #321 (line in Coconut source)
            err(0, (_coconut_op_U3c_U3e)(utok("b"), elabel("thing"))),  #322 (line in Coconut source)
            "b"),  #323 (line in Coconut source)
        (takeP(Just("thing"), 3), "ab", err(2, (_coconut_op_U3c_U3e)(ueof, elabel("thing"))), "ab"),  #325 (line in Coconut source)
        (eol, "x", err(0, (_coconut_op_U3c_U3e)(utok("x"), elabel("end of line"))), "x"),  #326 (line in Coconut source)
        (unexpected(Label("bug")), "x", err(0, ulabel("bug")), "x"),  #327 (line in Coconut source)
        (customFailure(12), "x", errFancy(0, fancy(ErrorCustom(12))), "x"),  #328 (line in Coconut source)
        (failure(nothing, [Label("cat"),]), "x", err(0, elabel("cat")), "x")])  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tokens)  #289 (line in Coconut source)


number: T.Any = L.decimal  #333 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #333 (line in Coconut source)


def test_combinators() -> None:  #336 (line in Coconut source)
    comma = char(",")  #337 (line in Coconut source)
    x = char("x")  #338 (line in Coconut source)
    parses([  #339 (line in Coconut source)
        (sepBy(number, comma), "1,2,3;", [1, 2, 3], ";"),  #340 (line in Coconut source)
        (sepBy(number, comma), ";", [], ";"),  #341 (line in Coconut source)
        (sepEndBy(number, comma), "1,2,;", [1, 2], ";"),  #342 (line in Coconut source)
        (sepEndBy1(number, comma), "1,2;", [1, 2], ";"),  #343 (line in Coconut source)
        (endBy(number, comma), "1,2,;", [1, 2], ";"),  #344 (line in Coconut source)
        (endBy1(number, comma), "1,;", [1,], ";"),  #345 (line in Coconut source)
        (between(char("("), char(")"), number), "(12)", 12, ""),  #346 (line in Coconut source)
        (count(2, x), "xxx", ["x", "x"], "x"),  #347 (line in Coconut source)
        (count_(1, 2, x), "xxx", ["x", "x"], "x"),  #348 (line in Coconut source)
        (count_(2, 1, x), "xxx", [], "xxx"),  #349 (line in Coconut source)
        (manyTill(anySingle, comma), "ab,c", ["a", "b"], "c"),  #350 (line in Coconut source)
        (manyTill_(anySingle, number), "ab12c", (["a", "b"], 12), "c"),  #351 (line in Coconut source)
        (someTill(anySingle, comma), ",,c", [",",], "c"),  #352 (line in Coconut source)
        (someTill_(anySingle, comma), ",,c", ([",",], ","), "c"),  #353 (line in Coconut source)
        (skipMany(x), "xxy", (), "y"),  #354 (line in Coconut source)
        (skipSome(x), "xxy", (), "y"),  #355 (line in Coconut source)
        (skipCount(2, x), "xxx", (), "x"),  #356 (line in Coconut source)
        (skipManyTill(anySingle, number), "ab12", 12, ""),  #357 (line in Coconut source)
        (skipSomeTill(anySingle, number), "1234", 234, ""),  #358 (line in Coconut source)
        (eitherP(x, number), "12", Right(12), ""),  #359 (line in Coconut source)
        (choice([x, comma]), ",", ",", ""),  #360 (line in Coconut source)
        (option("d", x), "y", "d", "y")])  #361 (line in Coconut source)
    fails([  #363 (line in Coconut source)
        (sepBy1(number, comma), "1,x", err(2, (_coconut_op_U3c_U3e)(utok("x"), elabel("integer"))), "x"), (  #364 (line in Coconut source)
            endBy(number, comma),  #366 (line in Coconut source)
            "1x",  #367 (line in Coconut source)
            err(1, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(utok("x"), elabel("digit")), etok(","))),  #368 (line in Coconut source)
            "x"),  #369 (line in Coconut source)
        (count_(2, 3, x), "xy", err(1, (_coconut_op_U3c_U3e)(utok("y"), etok("x"))), "y")])  #371 (line in Coconut source)
    # none of these use the stack
    n = 20000  #374 (line in Coconut source)
    nested = lazy(lambda: (_coconut_op_U3c_U7c_U3e)(between(char("("), char(")"), nested), asParsec(pure(0))))  #375 (line in Coconut source)
    assert prs(nested, "(" * n + ")" * n) == 0  #376 (line in Coconut source)
    assert len(prs(manyTill(anySingle, comma), "a" * n + ",")) == n  #377 (line in Coconut source)
    assert len(prs(sepEndBy(x, comma), "x," * n)) == n  #378 (line in Coconut source)

    @_coconut_tco  #380 (line in Coconut source)
    def count_down(i: int) -> T.Any:  #380 (line in Coconut source)
        if i == 0:  #381 (line in Coconut source)
            return _coconut_tail_call_of(asParsec)(pure(0))  #381 (line in Coconut source)
        return _coconut_tail_call_of(x.__bind__)(lambda _: count_down(i - 1))  #381 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(count_down, None, lambda: {"int": lambda: int, "T": lambda: T})  #380 (line in Coconut source)


    assert prs(count_down(n), "x" * n) == 0  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_combinators)  #336 (line in Coconut source)


def test_errors_and_state() -> None:  #387 (line in Coconut source)
    e0, e1, e2 = (err(i, etok(c)) for i, c in enumerate("abc"))  #388 (line in Coconut source)
    @_coconut_tco  #389 (line in Coconut source)
    def _coconut_lambda_1(e):  #389 (line in Coconut source)
        return _coconut_tail_call_of(FancyError)(errorOffset(e) + 5, frozenset([ErrorCustom(1),]))  #389 (line in Coconut source)

    to_custom = _coconut_lambda_1  #389 (line in Coconut source)
    p = ((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(  #390 (line in Coconut source)
        registerParseError(e0),  #391 (line in Coconut source)
        region(to_custom, registerParseError(e1))),  #392 (line in Coconut source)
        registerParseError(e2)),  #393 (line in Coconut source)
        pure(1)))  #394 (line in Coconut source)
    state, result = runParser_(p, initialState("", "xyz"))  #396 (line in Coconut source)
    assert state.stateParseErrors == [e2, to_custom(e1), e0]  #397 (line in Coconut source)
    assert toList(result.x.bundleErrors) == [e0, e2, to_custom(e1)]  #398 (line in Coconut source)
    failing = (_coconut_op_U2a_U3e)(registerParseError(e2), region(to_custom, parseError(e0)))  #399 (line in Coconut source)
    assert toList(parse(failing, "", "").x.bundleErrors) == [e2, to_custom(e0)]  #400 (line in Coconut source)
    assert prs(registerFailure(Just(Label("x")), []), "") == err(0, ulabel("x"))  #401 (line in Coconut source)
    assert prs(registerFancyFailure([ErrorFail("x"),]), "") == errFancy(  #402 (line in Coconut source)
        0, fancy(ErrorFail("x")))  #403 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(err(1, etok("a")), err(2, etok("b"))) == err(2, etok("b"))  #405 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(err(1, etok("a")), errFancy(1, none)) == errFancy(1, none)  #406 (line in Coconut source)
    assert mapParseError((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), errFancy(1, fancy(ErrorCustom(1)))) == errFancy(  #407 (line in Coconut source)
        1, fancy(ErrorCustom(2)))  #408 (line in Coconut source)
    assert setErrorOffset(3, e0) == err(3, etok("a"))  #410 (line in Coconut source)
    parses([  #411 (line in Coconut source)
        ((_coconut_op_U2a_U3e)(string("ab\n\tc"), getSourcePos), "ab\n\tcd", SourcePos("", 2, 10), "d"),  #412 (line in Coconut source)
        ((_coconut_op_U2a_U3e)(string("ab"), getOffset), "abc", 2, "c"),  #413 (line in Coconut source)
        ((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(char("a"), setInput("xy")), char("x")), getOffset), "abc", 2, "y"),  #414 (line in Coconut source)
        ((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(setOffset(10), char("a")), getOffset), "abc", 11, "bc"),  #415 (line in Coconut source)
        (getInput, "abc", "abc", "abc")])  #416 (line in Coconut source)
    assert str(SourcePos("f", 1, 2)) == "f:1:2"  #418 (line in Coconut source)
    with pytest.raises(InvalidPosException):  #419 (line in Coconut source)
        mkPos(0)  #420 (line in Coconut source)
    assert attachSourcePos(ident, [1, 4], initialPosState("", "ab\ncd"))[0] == [  #421 (line in Coconut source)
        (1, SourcePos("", 1, 2)), (4, SourcePos("", 2, 2))]  #422 (line in Coconut source)
    assert unIO(parseTest(number, "x")) == ()  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_errors_and_state)  #387 (line in Coconut source)


class CustomErr(_coconut.NamedTuple("CustomErr", [("n", 'int')])):  #427 (line in Coconut source)
    __slots__ = ()  #427 (line in Coconut source)
    _coconut_is_data = True  #427 (line in Coconut source)
    __match_args__ = ('n',)  #427 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #427 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #427 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #427 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #427 (line in Coconut source)
    def __eq__(self, other):  #427 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #427 (line in Coconut source)
    def __hash__(self):  #427 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #427 (line in Coconut source)
    if not TYPE_CHECKING:  #427 (line in Coconut source)
        n: int  #427 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #427 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #427 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #427 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #427 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #427 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #427 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #427 (line in Coconut source)

    def __showErrorComponent__(self) -> str:  #428 (line in Coconut source)
        return "custom thing"  #428 (line in Coconut source)

    def __errorComponentLen__(self) -> int:  #429 (line in Coconut source)
        return self.n  #429 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #429 (line in Coconut source)

@_coconut_tco  #432 (line in Coconut source)
def message(s: T.Any, *errors: T.Any) -> str:  #432 (line in Coconut source)
    return _coconut_tail_call_of(errorBundlePretty)(ParseErrorBundle(fromList(errors), initialPosState("", s)))  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(message)  #432 (line in Coconut source)


def test_error_messages() -> None:  #436 (line in Coconut source)
    x = etok("x")  #437 (line in Coconut source)
    cases = [(  #438 (line in Coconut source)
            message("", err(0, none)),  #440 (line in Coconut source)
            "1:1:\n  |\n1 | <empty line>\n  | ^\nunknown parse error\n"), (  #441 (line in Coconut source)
            message("\tsomething", err(1, (_coconut_op_U3c_U3e)(utok("s"), x))),  #444 (line in Coconut source)
            "1:9:\n  |\n1 |         something\n  |         ^\nunexpected 's'\nexpecting 'x'\n"), (  #445 (line in Coconut source)
            message("abc\x01def\x01ghi", err(4, (_coconut_op_U3c_U3e)(utok("d"), x))),  #448 (line in Coconut source)
            "1:4:\n  |\n1 | abc\x01def\x01ghi\n  |    ^\nunexpected 'd'\nexpecting 'x'\n"), (  #449 (line in Coconut source)
            message("日本\tx", err(3, (_coconut_op_U3c_U3e)(utok("x"), etok("d")))),  #452 (line in Coconut source)
            "1:9:\n  |\n1 | 日本    x\n  |         ^\nunexpected 'x'\nexpecting 'd'\n"), (  #453 (line in Coconut source)
            message(b"\xad" * 8 + b"x", err(8, (_coconut_op_U3c_U3e)(utok(b"x"), etok(b"d")))),  #456 (line in Coconut source)
            "1:1:\n  |\n1 | " + "\xad" * 8 + "x\n  | ^\nunexpected 'x'\nexpecting 'd'\n"), (  #457 (line in Coconut source)
            message("abc\n", err(3, (_coconut_op_U3c_U3e)(utok("\n"), elabel("end of line")))),  #460 (line in Coconut source)
            "1:4:\n  |\n1 | abc\n  |    ^\nunexpected newline\nexpecting end of line\n"), (  #461 (line in Coconut source)
            message("\tfoobar", err(1, (_coconut_op_U3c_U3e)(utoks("foo"), utoks("rar")))),  #464 (line in Coconut source)
            "1:9:\n  |\n1 |         foobar\n  |         ^^^\nunexpected \"rar\"\n"), (  #465 (line in Coconut source)
            message("\tfoobar", errFancy(1, fancy(ErrorCustom(CustomErr(5))))),  #468 (line in Coconut source)
            "1:9:\n  |\n1 |         foobar\n  |         ^^^^^\ncustom thing\n"), (  #469 (line in Coconut source)
            message("foobar\n", err(4, (_coconut_op_U3c_U3e)(utoks("foobar"), etoks("foobar")))),  #472 (line in Coconut source)
            "1:5:\n  |\n1 | foobar\n  |     ^^^\nunexpected \"foobar\"\nexpecting \"foobar\"\n"), (  #473 (line in Coconut source)
            message("", err(3, (_coconut_op_U3c_U3e)(ueof, x))),  #476 (line in Coconut source)
            "1:1:\n  |\n1 | <empty line>\n  | ^\nunexpected end of input\nexpecting 'x'\n"), (  #477 (line in Coconut source)
            message("구구 이면", err(3, (_coconut_op_U3c_U3e)(utok("이"), etok("구")))),  #480 (line in Coconut source)
            "1:6:\n  |\n1 | 구구 이면\n  |      ^^\nunexpected '이'\nexpecting '구'\n"), (  #481 (line in Coconut source)
            message(  #484 (line in Coconut source)
                "something\ngood\n",  #485 (line in Coconut source)
                err(2, (_coconut_op_U3c_U3e)(utok("m"), x)),  #486 (line in Coconut source)
                err(10, (_coconut_op_U3c_U3e)(utok("g"), etok("y")))),  #487 (line in Coconut source)
            "1:3:\n  |\n1 | something\n  |   ^\nunexpected 'm'\nexpecting 'x'\n\n2:1:\n  |\n2 | good\n  | ^\nunexpected 'g'\nexpecting 'y'\n"),  #489 (line in Coconut source)
        (parseErrorPretty((_coconut_op_U3c_U3e)(none, err(0, none))), "offset=0:\nunknown parse error\n"), (  #491 (line in Coconut source)
            str(err(0, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(utoks("foo"), etoks("bar")), etoks("baz")))),  #493 (line in Coconut source)
            'offset=0:\nunexpected "foo"\nexpecting "bar" or "baz"\n'), (  #494 (line in Coconut source)
            parseErrorPretty(  #497 (line in Coconut source)
                errFancy(0, (_coconut_op_U3c_U3e)(fancy(ErrorFail("foo")), fancy(ErrorFail("bar"))))),  #498 (line in Coconut source)
            "offset=0:\nbar\nfoo\n"),  #500 (line in Coconut source)
        (parseErrorTextPretty(errFancy(0, (_coconut_op_U3c_U3e)(none, fancy(ErrorFail("x"))))), "x\n"), (  #502 (line in Coconut source)
            parseErrorTextPretty(FancyError(0, frozenset())),  #504 (line in Coconut source)
            "unknown fancy parse error\n"),  #505 (line in Coconut source)
        (showErrorItem(Tokens("\r\n")), "crlf newline"),  #507 (line in Coconut source)
        (showErrorItem(Tokens("a\tb")), '"a<tab>b"'),  #508 (line in Coconut source)
        (showErrorItem(Tokens(" ")), "space"), (  #509 (line in Coconut source)
            parseErrorTextPretty(err(0, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(elabel("a"), elabel("b")), elabel("c")))),  #511 (line in Coconut source)
            "expecting a, b, or c\n")]  #512 (line in Coconut source)
    assert [actual for actual, _ in cases] == [expected for _, expected in cases]  #515 (line in Coconut source)
    # the prefix of the line is still known when a second error is on it
    assert message("ab cd", err(1, utok("b")), err(4, utok("d"))).count("1 | ab cd") == 2  #517 (line in Coconut source)
    assert shown(between(char("["), char("]"), sepBy(number, char(","))), "[1,x]", "input") == (  #518 (line in Coconut source)
        "input:1:4:\n  |\n1 | [1,x]\n  |    ^\nunexpected 'x'\nexpecting integer\n")  #519 (line in Coconut source)
    assert (  #521 (line in Coconut source)
        errorBundlePrettyForGhcPreProcessors(parse(number, "f.x", "x").x)  #522 (line in Coconut source)
        == "f.x:1:1: unexpected 'x'\n expecting integer")  #523 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_error_messages)  #436 (line in Coconut source)


sc: T.Any = L.space(takeWhile1P(nothing, (lambda c: c in " \t")), empty, empty)  #527 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #527 (line in Coconut source)
scn: T.Any = L.space(space1, L.skipLineComment("//"), L.skipBlockComment("/*", "*/"))  #528 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #528 (line in Coconut source)
b: T.Any = _coconut_partial(L.symbol, sc)  #529 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #529 (line in Coconut source)


@_coconut_tco  #532 (line in Coconut source)
def ii(ordering: T.Any, reference: int, actual: int) -> T.Any:  #532 (line in Coconut source)
    return _coconut_tail_call_of(fancy)(ErrorIndentation(ordering, reference, actual))  #533 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ii)  #532 (line in Coconut source)


def test_lexer() -> None:  #536 (line in Coconut source)
    parses([  #537 (line in Coconut source)
        ((_coconut_op_U2a_U3e)(scn, takeRest), " // x\n /* y \n*/z", "z", ""),  #538 (line in Coconut source)
        ((_coconut_op_U2a_U3e)(  #539 (line in Coconut source)
            L.skipBlockCommentNested("(*", "*)"), takeRest),  #540 (line in Coconut source)
            "(* a (* b *) c *)d",  #541 (line in Coconut source)
            "d",  #542 (line in Coconut source)
            ""),  #543 (line in Coconut source)
        (L.symbol_(sc, "SELECT"), "select x", "select", "x"),  #545 (line in Coconut source)
        (L.lexeme(scn, L.decimal), "12 // x\ny", 12, "y"),  #546 (line in Coconut source)
        (L.binary, "1012", 5, "2"),  #547 (line in Coconut source)
        (L.octal, "178", 15, "8"),  #548 (line in Coconut source)
        (L.hexadecimal, "fFg", 255, "g"),  #549 (line in Coconut source)
        (L.scientific, "12", Scientific(12), ""),  #550 (line in Coconut source)
        (L.scientific, "12.50e-3", sci("12.50e-3"), ""),  #551 (line in Coconut source)
        (L.scientific, "12.err", Scientific(12), ".err"),  #552 (line in Coconut source)
        (L.scientific, "12.5err", sci("12.5"), "err"),  #553 (line in Coconut source)
        (L.float, "123e3", 123e3, ""),  #554 (line in Coconut source)
        (L.float, "123E+3", 123e3, ""),  #555 (line in Coconut source)
        (L.float, "1.5e-3x", 1.5e-3, "x"),  #556 (line in Coconut source)
        (L.signed(hidden(space), L.decimal), "- 123", -123, ""),  #557 (line in Coconut source)
        (L.signed(hidden(space), L.decimal), "+123", 123, ""),  #558 (line in Coconut source)
        (L.signed(space, L.float), "-1.5", -1.5, ""),  #559 (line in Coconut source)
        (L.charLiteral, "\\1114111\\&x", chr(1114111), "\\&x"),  #560 (line in Coconut source)
        (L.charLiteral, "\\n", "\n", ""),  #561 (line in Coconut source)
        (L.charLiteral, "ab", "a", "b"),  #562 (line in Coconut source)
        ((_coconut_op_U2a_U3e)(  #563 (line in Coconut source)
            char('"'), manyTill(L.charLiteral, char('"'))),  #564 (line in Coconut source)
            '"a\\"b"',  #565 (line in Coconut source)
            ["a", '"', "b"],  #566 (line in Coconut source)
            "")])  #567 (line in Coconut source)
    fails([  #570 (line in Coconut source)
        (L.decimal, "a", err(0, (_coconut_op_U3c_U3e)(utok("a"), elabel("integer"))), "a"),  #571 (line in Coconut source)
        (L.hexadecimal, "", err(0, (_coconut_op_U3c_U3e)(ueof, elabel("hexadecimal integer"))), ""),  #572 (line in Coconut source)
        (L.scientific, "", err(0, (_coconut_op_U3c_U3e)(ueof, elabel("digit"))), ""),  #573 (line in Coconut source)
        ((_coconut_op_U3c_U2a)(  #574 (line in Coconut source)
            L.scientific, empty),  #575 (line in Coconut source)
            "1.5",  #576 (line in Coconut source)
            err(3, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(etok("E"), etok("e")), elabel("digit"))),  #577 (line in Coconut source)
            ""), (  #578 (line in Coconut source)
            L.float,  #581 (line in Coconut source)
            "12",  #582 (line in Coconut source)
            err(2, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(ueof, etok(".")), etok("E")), etok("e")), elabel("digit"))),  #583 (line in Coconut source)
            ""),  #584 (line in Coconut source)
        (L.charLiteral, "\\", err(0, (_coconut_op_U3c_U3e)(utok("\\"), elabel("literal character"))), "\\"), (  #586 (line in Coconut source)
            L.signed(hidden(space), L.decimal),  #588 (line in Coconut source)
            " 1",  #589 (line in Coconut source)
            err(0, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(utok(" "), etok("+")), etok("-")), elabel("integer"))),  #590 (line in Coconut source)
            " 1")])  #591 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lexer)  #536 (line in Coconut source)


def test_indentation() -> None:  #596 (line in Coconut source)
    items = lambda name: (lambda xs: asParsec(pure((name, xs))))  #597 (line in Coconut source)
    level_c = L.indentBlock(scn, (_coconut_op_U3c_U24)(L.IndentNone("c"), b("c")))  #598 (line in Coconut source)
    level_b = L.indentBlock(scn, (_coconut_op_U3c_U24)(L.IndentSome(nothing, items("b"), level_c), b("b")))  #599 (line in Coconut source)
    level_a = L.indentBlock(scn, (_coconut_op_U3c_U24)(L.IndentMany(nothing, items("a"), level_b), b("a")))  #600 (line in Coconut source)
    at_5: T.Any = L.indentBlock(scn, (_coconut_op_U3c_U24)(L.IndentSome(Just(5), items("a"), b("b")), b("a")))  #601 (line in Coconut source)
    flat: T.Any = L.indentBlock(scn, (_coconut_op_U3c_U24)(L.IndentMany(nothing, items("a"), b("b")), b("a")))  #602 (line in Coconut source)
    fold: T.Any = L.lineFold(scn, lambda inside: (_coconut_op_U3c_U2a)(sepBy1(char("w"), try_(inside)), scn))  #603 (line in Coconut source)
    parses([  #604 (line in Coconut source)
        ((_coconut_op_U3c_U2a)(  #605 (line in Coconut source)
            level_a, eof),  #606 (line in Coconut source)
            "a\n  b\n    c\n  b\n    c\n    c",  #607 (line in Coconut source)
            ("a", [("b", ["c",]), ("b", ["c", "c"])]),  #608 (line in Coconut source)
            ""),  #609 (line in Coconut source)
        (flat, "a\n b\n ", ("a", ["b",]), ""),  #611 (line in Coconut source)
        (flat, "a\n // nothing\n", ("a", []), ""),  #612 (line in Coconut source)
        (flat, "a  ", ("a", []), ""),  #613 (line in Coconut source)
        (many(flat), "a\n b\na\n", [("a", ["b",]), ("a", [])], ""),  #614 (line in Coconut source)
        (at_5, "a\n    b\n    b\nc", ("a", ["b", "b"]), "c"),  #615 (line in Coconut source)
        (fold, "w w\n  w\nw", ["w",] * 3, "w"),  #616 (line in Coconut source)
        (L.nonIndented(scn, char("a")), "\n\na", "a", ""),  #617 (line in Coconut source)
        (L.indentGuard(scn, gt, 2), "\n   a", 4, "a")])  #618 (line in Coconut source)
    fails([  #620 (line in Coconut source)
        (at_5, "a\n  b\n", errFancy(4, ii(eq, 5, 3)), "b\n"),  #621 (line in Coconut source)
        ((_coconut_op_U3c_U2a)(level_a, eof), "a\n  b\n  c", errFancy(8, ii(gt, 3, 3)), "c"),  #622 (line in Coconut source)
        ((_coconut_op_U3c_U2a)(level_a, eof), "a\n  b\n   c\n b\n", errFancy(12, ii(eq, 3, 2)), "b\n"),  #623 (line in Coconut source)
        ((_coconut_op_U3c_U2a)(level_a, eof), "a\nb", err(2, (_coconut_op_U3c_U3e)(utok("b"), eeof)), "b"),  #624 (line in Coconut source)
        (L.nonIndented(scn, char("a")), " a", errFancy(1, ii(eq, 1, 2)), "a")])  #625 (line in Coconut source)
    assert shown(L.nonIndented(scn, char("a")), " a").endswith(  #627 (line in Coconut source)
        "incorrect indentation (got 2, should be equal to 1)\n")  #628 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_indentation)  #596 (line in Coconut source)


def test_bytes_and_other_tokens() -> None:  #632 (line in Coconut source)
    parses([  #633 (line in Coconut source)
        ((_coconut_op_U2a_U3e)(B.string(b"ab"), B.digitChar), b"ab1c", 49, b"c"),  #634 (line in Coconut source)
        (B.char_(65), b"a", 97, b""),  #635 (line in Coconut source)
        (B.string_(b"AB"), b"aBc", b"aB", b"c"),  #636 (line in Coconut source)
        ((_coconut_op_U2a_U3e)(B.hspace, B.eol), b" \r\n", b"\r\n", b""),  #637 (line in Coconut source)
        ((_coconut_op_U2a_U3e)(  #638 (line in Coconut source)
            BL.symbol(B.space, b"x"), BL.signed(B.space, BL.float)),  #639 (line in Coconut source)
            b"x -1.5e1",  #640 (line in Coconut source)
            -15.0,  #641 (line in Coconut source)
            b""),  #642 (line in Coconut source)
        (BL.hexadecimal, b"ff", 255, b""),  #644 (line in Coconut source)
        (BL.scientific, b"12.5E+1", sci("12.5e1"), b""),  #645 (line in Coconut source)
        (Bin.word16be, b"\x01\x02\x03", 258, b"\x03"),  #646 (line in Coconut source)
        (Bin.word16le, b"\x01\x02\x03", 513, b"\x03"),  #647 (line in Coconut source)
        (Bin.int8, b"\xff", -1, b""),  #648 (line in Coconut source)
        (count(2, Bin.int32le), b"\1\0\0\0\xfe\xff\xff\xff", [1, -2], b"")])  #649 (line in Coconut source)
    assert (  #651 (line in Coconut source)
        shown(B.char(10), b"abc")  #652 (line in Coconut source)
        == "1:1:\n  |\n1 | abc\n  | ^\nunexpected 'a'\nexpecting newline\n")  #653 (line in Coconut source)
    assert prs(Bin.word32be, b"\1") == err(1, (_coconut_op_U3c_U3e)(ueof, elabel("big-endian 32 bit word")))  #655 (line in Coconut source)

    words = [Word("let", 1), Word("x", 5), Word("=", 7)]  #657 (line in Coconut source)
    name = satisfy(((lambda _: _.text.isalpha()) if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _.text.isalpha())))  #658 (line in Coconut source)
    parses([((_coconut_op_U2a_U3e)(single(words[0]), name), words, words[1], words[2:]),])  #659 (line in Coconut source)
    assert (  #660 (line in Coconut source)
        shown((_coconut_op_U2a_U3e)(many(name), eof), words) == "3:7:\nunexpected =\nexpecting end of input\n")  #661 (line in Coconut source)
    assert shown((_coconut_op_U2a_U3e)(many(name), name), words[:2]) == "3:5:\nunexpected end of input\n"  #663 (line in Coconut source)
    assert prs((_coconut_op_U3c_U24_U3e)(sum, many(single(1))), [1, 1, 1, 2]) == 3  #664 (line in Coconut source)
    assert shown(single(1), [2,]) == "1:1:\nunexpected 2\nexpecting 1\n"  #665 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bytes_and_other_tokens)  #632 (line in Coconut source)


class Word(_coconut.NamedTuple("Word", [("text", 'str'), ("column", 'int')])):  #668 (line in Coconut source)
    __slots__ = ()  #668 (line in Coconut source)
    _coconut_is_data = True  #668 (line in Coconut source)
    __match_args__ = ('text', 'column')  #668 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #668 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #668 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #668 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #668 (line in Coconut source)
    def __eq__(self, other):  #668 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #668 (line in Coconut source)
    def __hash__(self):  #668 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #668 (line in Coconut source)
    if not TYPE_CHECKING:  #668 (line in Coconut source)
        text: str  #668 (line in Coconut source)
        column: int  #668 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #668 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #668 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #668 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #668 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #668 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text, column,) = _coconut.data_field_getters(2)  #668 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #668 (line in Coconut source)

    def __str__(self) -> str:  #669 (line in Coconut source)
        return self.text  #669 (line in Coconut source)

    @_coconut_tco  #670 (line in Coconut source)
    def __sourcePos__(self) -> SourcePos:  #670 (line in Coconut source)
        return _coconut_tail_call_of(SourcePos)("", 3, self.column)  #670 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text', 'column'))  #670 (line in Coconut source)

def test_debug(capsys: T.Any) -> None:  #673 (line in Coconut source)
    cases = [(  #674 (line in Coconut source)
            dbg("char", char("a")),  #676 (line in Coconut source)
            "ab",  #677 (line in Coconut source)
            "char> IN: \"ab\"\nchar> MATCH (COK): 'a'\nchar> VALUE: \"a\"\nchar> HINTS: []\n\n"), (  #678 (line in Coconut source)
            dbg("a or b", optional((_coconut_op_U3c_U7c_U3e)(char("a"), char("b")))),  #681 (line in Coconut source)
            "",  #682 (line in Coconut source)
            "a or b> IN: <EMPTY>\na or b> MATCH (EOK): <EMPTY>\na or b> VALUE: Nothing\na or b> HINTS: ['a','b']\n\n"), (  #683 (line in Coconut source)
            dbg("chars", (_coconut_op_U2a_U3e)(char("a"), char("c"))),  #686 (line in Coconut source)
            "abc",  #687 (line in Coconut source)
            "chars> IN: \"abc\"\nchars> MATCH (CERR): 'a'\nchars> ERROR:\nchars> offset=1:\nchars> unexpected 'b'\nchars> expecting 'c'\n\n"), (  #688 (line in Coconut source)
            dbg_("p", asParsec(pure(1))),  #691 (line in Coconut source)
            "x",  #692 (line in Coconut source)
            "p> IN: 'x'\np> MATCH (EOK): <EMPTY>\np> VALUE: NOT SHOWN\np> HINTS: []\n\n")]  #693 (line in Coconut source)
    assert [(parse(p, "", s), capsys.readouterr().err)[1] for p, s, _ in cases] == [  #696 (line in Coconut source)
        e for _, _, e in cases]  #697 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_debug)  #673 (line in Coconut source)


def test_do_notation_and_transformers() -> None:  #701 (line in Coconut source)
    @do  #702 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Parsec": lambda: not TYPE_CHECKING and Parsec, "_coconut": lambda: not TYPE_CHECKING and _coconut, "int": lambda: not TYPE_CHECKING and int, "str": lambda: not TYPE_CHECKING and str})  #703 (line in Coconut source)
    async def pair() -> Parsec[(_coconut.typing.Tuple[int, str])]:  #703 (line in Coconut source)
        n = await L.lexeme(space, L.decimal)  #704 (line in Coconut source)
        name = await some(letterChar)  #705 (line in Coconut source)
        return pure((n, "".join(name)))  #706 (line in Coconut source)


    assert parseMaybe(pair(), "12 abc") == Just((12, "abc"))  #708 (line in Coconut source)
    assert parseMaybe(pair(), "12 abc!") == nothing  #709 (line in Coconut source)
    # a transformer over the parser, whose many comes from <|>
    counted = many_of(lift(char("x")).__bind__(lambda x: (_coconut_op_U24_U3e)(modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), x)))  #711 (line in Coconut source)
    assert prs(runStateT(counted, 0), "xxxy") == (["x",] * 3, 3)  #712 (line in Coconut source)
    # (MaybeT's <|> only catches its own failures, not the parser's)
    assert parseMaybe(runMaybeT(many_of(lift(char("x")))), "xx") == nothing  #714 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_do_notation_and_transformers)  #701 (line in Coconut source)
