#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcbd40c05

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Commonmark/Extensions/FancyList.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Commonmark.Extensions.FancyList: lists with other numbers, such as "a.", "(iv)",
or "C)".
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)
import re as _re  #7 (line in Coconut source)

from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.do_notation import do  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Commonmark.Blocks import BlockParser  #12 (line in Coconut source)
from prelude.Commonmark.Blocks import bulletListMarker  #12 (line in Coconut source)
from prelude.Commonmark.Blocks import getParentListType  #12 (line in Coconut source)
from prelude.Commonmark.Blocks import listItemSpec  #12 (line in Coconut source)
from prelude.Commonmark.Syntax import SyntaxSpec  #18 (line in Coconut source)
from prelude.Commonmark.Tokens import LineEnd  #19 (line in Coconut source)
from prelude.Commonmark.Tokens import Spaces  #19 (line in Coconut source)
from prelude.Commonmark.TokParsers import anyTok  #20 (line in Coconut source)
from prelude.Commonmark.TokParsers import guard_  #20 (line in Coconut source)
from prelude.Commonmark.TokParsers import satisfyWord  #20 (line in Coconut source)
from prelude.Commonmark.TokParsers import symbol  #20 (line in Coconut source)
from prelude.Commonmark.Types import Decimal  #21 (line in Coconut source)
from prelude.Commonmark.Types import DelimiterType  #21 (line in Coconut source)
from prelude.Commonmark.Types import EnumeratorType  #21 (line in Coconut source)
from prelude.Commonmark.Types import ListType  #21 (line in Coconut source)
from prelude.Commonmark.Types import LowerAlpha  #21 (line in Coconut source)
from prelude.Commonmark.Types import LowerRoman  #21 (line in Coconut source)
from prelude.Commonmark.Types import OneParen  #21 (line in Coconut source)
from prelude.Commonmark.Types import OrderedList  #21 (line in Coconut source)
from prelude.Commonmark.Types import Period  #21 (line in Coconut source)
from prelude.Commonmark.Types import TwoParens  #21 (line in Coconut source)
from prelude.Commonmark.Types import UpperAlpha  #21 (line in Coconut source)
from prelude.Commonmark.Types import UpperRoman  #21 (line in Coconut source)
from prelude.Text.Parsec import choice  #35 (line in Coconut source)
from prelude.Text.Parsec import lazy  #35 (line in Coconut source)
from prelude.Text.Parsec import lookAhead  #35 (line in Coconut source)
from prelude.Text.Parsec import option  #35 (line in Coconut source)
from prelude.Text.Parsec import parserZero  #35 (line in Coconut source)
from prelude.Text.Parsec import try_  #35 (line in Coconut source)

_digits = {  #37 (line in Coconut source)
    "m": 1000,  #38 (line in Coconut source)
    "cm": 900,  #39 (line in Coconut source)
    "d": 500,  #40 (line in Coconut source)
    "cd": 400,  #41 (line in Coconut source)
    "c": 100,  #42 (line in Coconut source)
    "xc": 90,  #43 (line in Coconut source)
    "l": 50,  #44 (line in Coconut source)
    "xl": 40,  #45 (line in Coconut source)
    "x": 10,  #46 (line in Coconut source)
    "ix": 9,  #47 (line in Coconut source)
    "v": 5,  #48 (line in Coconut source)
    "iv": 4,  #49 (line in Coconut source)
    "i": 1}  #50 (line in Coconut source)

_roman = _re.compile("m*(cm)?d?(cd)?c*(xc)?l?(xl)?x*(ix)?v?(iv)?i*")  #53 (line in Coconut source)


def _from_roman(word: str) -> int:  #56 (line in Coconut source)
    """What a Roman numeral stands for, or 0 if it isn't one."""  #57 (line in Coconut source)
    return (  #58 (line in Coconut source)
        sum((_digits[digit[0]] for digit in _re.finditer("cm|cd|xc|xl|ix|iv|.", word)))  #59 (line in Coconut source)
        if _roman.fullmatch(word)  #60 (line in Coconut source)
        else 0)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_roman)  #56 (line in Coconut source)


if TYPE_CHECKING:  #65 (line in Coconut source)
    @_coconut_tco  #65 (line in Coconut source)
    def _number(kind: EnumeratorType) -> BlockParser[int]:  #65 (line in Coconut source)
        """A number of this type."""  #65 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #65 (line in Coconut source)
            if _coconut.isinstance(kind, _coconut.unhandled_data_type(Decimal, 0)[0] or Decimal) or _coconut.isinstance(kind, _coconut.unhandled_data_type(LowerAlpha, 0)[0] or LowerAlpha) or _coconut.isinstance(kind, _coconut.unhandled_data_type(UpperAlpha, 0)[0] or UpperAlpha) or _coconut.isinstance(kind, _coconut.unhandled_data_type(LowerRoman, 0)[0] or LowerRoman) or _coconut.isinstance(kind, _coconut.unhandled_data_type(UpperRoman, 0)[0] or UpperRoman):  #65 (line in Coconut source)
                pass  #65 (line in Coconut source)
            else:  #65 (line in Coconut source)
                _coconut.match_must_be_total(kind)  #65 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Decimal, 'Decimal', 0)  # type: _coconut_matched_fields  #68 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, LowerAlpha, 'LowerAlpha', 0)  # type: _coconut_matched_fields  #72 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, UpperAlpha, 'UpperAlpha', 0)  # type: _coconut_matched_fields  #73 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, LowerRoman, 'LowerRoman', 0)  # type: _coconut_matched_fields  #74 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, UpperRoman, 'UpperRoman', 0)  # type: _coconut_matched_fields  #75 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Decimal, _coconut.typing.cast(Decimal, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #68 (line in Coconut source)
        if _coconut.is_instance(kind, _coconut_case_instance_0):  #68 (line in Coconut source)
            return satisfyWord(lambda word: word.isdecimal() and len(word) < 10).__fmap__(  #69 (line in Coconut source)
                lambda tok: int(tok.tokContents))  #70 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(LowerAlpha, _coconut.typing.cast(LowerAlpha, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #72 (line in Coconut source)
        if _coconut.is_instance(kind, _coconut_case_instance_1):  #72 (line in Coconut source)
            return _letter(str.islower, "a")  #72 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(UpperAlpha, _coconut.typing.cast(UpperAlpha, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #73 (line in Coconut source)
        if _coconut.is_instance(kind, _coconut_case_instance_2):  #73 (line in Coconut source)
            return _letter(str.isupper, "A")  #73 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(LowerRoman, _coconut.typing.cast(LowerRoman, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #74 (line in Coconut source)
        if _coconut.is_instance(kind, _coconut_case_instance_3):  #74 (line in Coconut source)
            return _numeral(str.islower)  #74 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(UpperRoman, _coconut.typing.cast(UpperRoman, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #75 (line in Coconut source)
        if _coconut.is_instance(kind, _coconut_case_instance_4):  #75 (line in Coconut source)
            return _numeral(str.isupper)  #75 (line in Coconut source)


        raise _coconut.NotImplementedError  #65 (line in Coconut source)
else:  #65 (line in Coconut source)
    @_coconut_tco  #65 (line in Coconut source)
    @_coconut_match_params('1 kind', {"kind": 'EnumeratorType', "return": 'BlockParser[int]'})  #65 (line in Coconut source)
    def _number(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #65 (line in Coconut source)
        """A number of this type."""  #65 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #65 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #65 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #65 (line in Coconut source)
        if not _coconut_match_check_0:  #68 (line in Coconut source)
            if _coconut_match_args_len == 1:  #68 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #68 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Decimal if TYPE_CHECKING or _coconut_type(Decimal) is _coconut_type else _coconut_checkable(Decimal)):  #68 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Decimal, 'Decimal', 0)  # type: _coconut_matched_fields  #68 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #68 (line in Coconut source)
                        if not _coconut_match_kwargs:  #68 (line in Coconut source)
                            _coconut_match_check_0 = True  #68 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #68 (line in Coconut source)
                        _coconut_match_check_0 = None  #68 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Decimal, 'Decimal', 0, ())  #68 (line in Coconut source)
            if _coconut_match_check_0:  #68 (line in Coconut source)

                return _coconut_tail_call_of(satisfyWord(lambda word: word.isdecimal() and len(word) < 10).__fmap__)(  #69 (line in Coconut source)
                    lambda tok: int(tok.tokContents))  #70 (line in Coconut source)

        if not _coconut_match_check_0:  #72 (line in Coconut source)
            if _coconut_match_args_len == 1:  #72 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #72 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, LowerAlpha if TYPE_CHECKING or _coconut_type(LowerAlpha) is _coconut_type else _coconut_checkable(LowerAlpha)):  #72 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, LowerAlpha, 'LowerAlpha', 0)  # type: _coconut_matched_fields  #72 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #72 (line in Coconut source)
                        if not _coconut_match_kwargs:  #72 (line in Coconut source)
                            _coconut_match_check_0 = True  #72 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #72 (line in Coconut source)
                        _coconut_match_check_0 = None  #72 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, LowerAlpha, 'LowerAlpha', 0, ())  #72 (line in Coconut source)
            if _coconut_match_check_0:  #72 (line in Coconut source)

                return _coconut_tail_call_of(_letter)(str.islower, "a")  #72 (line in Coconut source)

        if not _coconut_match_check_0:  #73 (line in Coconut source)
            if _coconut_match_args_len == 1:  #73 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #73 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, UpperAlpha if TYPE_CHECKING or _coconut_type(UpperAlpha) is _coconut_type else _coconut_checkable(UpperAlpha)):  #73 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, UpperAlpha, 'UpperAlpha', 0)  # type: _coconut_matched_fields  #73 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #73 (line in Coconut source)
                        if not _coconut_match_kwargs:  #73 (line in Coconut source)
                            _coconut_match_check_0 = True  #73 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #73 (line in Coconut source)
                        _coconut_match_check_0 = None  #73 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, UpperAlpha, 'UpperAlpha', 0, ())  #73 (line in Coconut source)
            if _coconut_match_check_0:  #73 (line in Coconut source)

                return _coconut_tail_call_of(_letter)(str.isupper, "A")  #73 (line in Coconut source)

        if not _coconut_match_check_0:  #74 (line in Coconut source)
            if _coconut_match_args_len == 1:  #74 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #74 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, LowerRoman if TYPE_CHECKING or _coconut_type(LowerRoman) is _coconut_type else _coconut_checkable(LowerRoman)):  #74 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, LowerRoman, 'LowerRoman', 0)  # type: _coconut_matched_fields  #74 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #74 (line in Coconut source)
                        if not _coconut_match_kwargs:  #74 (line in Coconut source)
                            _coconut_match_check_0 = True  #74 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #74 (line in Coconut source)
                        _coconut_match_check_0 = None  #74 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, LowerRoman, 'LowerRoman', 0, ())  #74 (line in Coconut source)
            if _coconut_match_check_0:  #74 (line in Coconut source)

                return _coconut_tail_call_of(_numeral)(str.islower)  #74 (line in Coconut source)

        if not _coconut_match_check_0:  #75 (line in Coconut source)
            if _coconut_match_args_len == 1:  #75 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #75 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, UpperRoman if TYPE_CHECKING or _coconut_type(UpperRoman) is _coconut_type else _coconut_checkable(UpperRoman)):  #75 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, UpperRoman, 'UpperRoman', 0)  # type: _coconut_matched_fields  #75 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #75 (line in Coconut source)
                        if not _coconut_match_kwargs:  #75 (line in Coconut source)
                            _coconut_match_check_0 = True  #75 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #75 (line in Coconut source)
                        _coconut_match_check_0 = None  #75 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, UpperRoman, 'UpperRoman', 0, ())  #75 (line in Coconut source)
            if _coconut_match_check_0:  #75 (line in Coconut source)

                return _coconut_tail_call_of(_numeral)(str.isupper)  #75 (line in Coconut source)



        if not _coconut_match_check_0:  #65 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _number', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #65 (line in Coconut source)




@_coconut_tco  #78 (line in Coconut source)
def _letter(has_case: _coconut.typing.Callable[[str], bool], first: str) -> BlockParser[int]:  #78 (line in Coconut source)
    return _coconut_tail_call_of(satisfyWord(lambda word: len(word) == 1 and word.isascii() and has_case(word)).__fmap__)(  #79 (line in Coconut source)
        lambda tok: ord(tok.tokContents) - ord(first) + 1)  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_letter)  #78 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def _numeral(has_case: _coconut.typing.Callable[[str], bool]) -> BlockParser[int]:  #84 (line in Coconut source)
    return _coconut_tail_call_of(satisfyWord(lambda word: len(word) < 10 and has_case(word) and _from_roman(word.lower()) > 0).__fmap__)(  #85 (line in Coconut source)
        lambda tok: _from_roman(tok.tokContents.lower()))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_numeral)  #84 (line in Coconut source)


@do  #90 (line in Coconut source)
@_coconut_lazy_annotated  #91 (line in Coconut source)
async def _with_kind(kind: EnumeratorType) -> BlockParser[(_coconut.typing.Tuple[int, EnumeratorType])]:  #91 (line in Coconut source)
    n = await _number(kind)  #92 (line in Coconut source)
    return pure((n, kind))  #93 (line in Coconut source)



@_coconut_tco  #96 (line in Coconut source)
def _ending(parens: bool) -> BlockParser[DelimiterType]:  #96 (line in Coconut source)
    if parens:  #97 (line in Coconut source)
        return _coconut_tail_call_of(symbol(")").__fmap__)(const(TwoParens()))  #97 (line in Coconut source)
    return _coconut_tail_call_of(choice)([  #97 (line in Coconut source)
        symbol(".").__fmap__(const(Period())), symbol(")").__fmap__(const(OneParen()))])  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ending)  #96 (line in Coconut source)


@do  #102 (line in Coconut source)
@_coconut_lazy_annotated  #103 (line in Coconut source)
async def _marker(  #103 (line in Coconut source)
    numbers: BlockParser[(_coconut.typing.Tuple[int, EnumeratorType])],  #104 (line in Coconut source)
    parens: bool  #105 (line in Coconut source)
    ) -> BlockParser[ListType]:  #106 (line in Coconut source)
    """The rest of a marker, whose number is one of these."""  #107 (line in Coconut source)
    start, kind = await numbers  #108 (line in Coconut source)
    delimiter = await _ending(parens)  #109 (line in Coconut source)
    if delimiter == Period() and kind in (UpperRoman(), UpperAlpha()):  #110 (line in Coconut source)
        # ("B. Russell" isn't a list)
        after = await lookAhead(anyTok)  #112 (line in Coconut source)
        await guard_(  #113 (line in Coconut source)
            (isinstance)(after.tokType, LineEnd) or  #114 (line in Coconut source)
            (isinstance)(after.tokType, Spaces)  #115 (line in Coconut source)
            and len(after.tokContents) > 1)  #116 (line in Coconut source)
    return pure(OrderedList(start, kind, delimiter))  #118 (line in Coconut source)



@do  #121 (line in Coconut source)
@_coconut_lazy_annotated  #122 (line in Coconut source)
async def _next_marker(  #122 (line in Coconut source)
    kind: EnumeratorType,  #123 (line in Coconut source)
    delimiter: DelimiterType  #124 (line in Coconut source)
    ) -> BlockParser[ListType]:  #125 (line in Coconut source)
    """A marker like those that a list already has."""  #126 (line in Coconut source)
    parens = delimiter == TwoParens()  #127 (line in Coconut source)
    if parens:  #128 (line in Coconut source)
        await symbol("(")  #129 (line in Coconut source)
    found = await _marker(_with_kind(kind), parens)  #130 (line in Coconut source)
    await guard_(T.cast(OrderedList, found).delimiter == delimiter)  #131 (line in Coconut source)
    return pure(found)  #132 (line in Coconut source)



@_coconut_tco  #135 (line in Coconut source)
def _only_one(word: str, kind: EnumeratorType) -> BlockParser[(_coconut.typing.Tuple[int, EnumeratorType])]:  #135 (line in Coconut source)
    return _coconut_tail_call_of(satisfyWord((_coconut_complex_partial(_coconut.operator.eq, {1: word}, 2, ()))).__fmap__)(const((1, kind)))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_only_one)  #135 (line in Coconut source)


@lazy  #139 (line in Coconut source)
@do  #140 (line in Coconut source)
@_coconut_lazy_annotated  #141 (line in Coconut source)
async def _fancy_marker() -> BlockParser[ListType]:  #141 (line in Coconut source)
    parent = await getParentListType  #142 (line in Coconut source)
    _coconut_case_match_to_0 = parent  #143 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #144 (line in Coconut source)
    if TYPE_CHECKING:  #144 (line in Coconut source)
        _coconut_match_set_name_kind = _coconut.unmatched  #144 (line in Coconut source)
        _coconut_match_set_name_delimiter = _coconut.unmatched  #144 (line in Coconut source)
        kind = _coconut.unmatched  #144 (line in Coconut source)
        delimiter = _coconut.unmatched  #144 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #144 (line in Coconut source)
        _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #144 (line in Coconut source)
        if _coconut_match_temp_10 is not None:  #144 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_temp_10[0]  #144 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_11, OrderedList if TYPE_CHECKING or _coconut_type(OrderedList) is _coconut_type else _coconut_checkable(OrderedList)):  #144 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, OrderedList, 'OrderedList', 3)  # type: _coconut_matched_fields  #144 (line in Coconut source)
                if _coconut_match_temp_12 is not None:  #144 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_12[1]  #144 (line in Coconut source)
                    _coconut_match_set_name_delimiter = _coconut_match_temp_12[2]  #144 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #144 (line in Coconut source)
    if _coconut_case_match_check_0:  #144 (line in Coconut source)
        kind = _coconut_match_set_name_kind  #144 (line in Coconut source)
        delimiter = _coconut_match_set_name_delimiter  #144 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #144 (line in Coconut source)
        going_on = try_(_next_marker(kind, delimiter))  #144 (line in Coconut source)
    else:  #145 (line in Coconut source)
        going_on = parserZero  #145 (line in Coconut source)
    # ("i" starts a list of Roman numerals, but goes on with one of letters)
    first = (  #147 (line in Coconut source)
        [_only_one("i", LowerRoman()), _only_one("I", UpperRoman())]  #148 (line in Coconut source)
        if parent == nothing  #149 (line in Coconut source)
        else [])  #150 (line in Coconut source)
    numbers = choice([  #152 (line in Coconut source)
        _with_kind(Decimal()),  #153 (line in Coconut source)
        *first,  #154 (line in Coconut source)
        *map(_with_kind, [LowerAlpha(), UpperAlpha(), LowerRoman(), UpperRoman()])])  #155 (line in Coconut source)
    return going_on.__alt__(  #157 (line in Coconut source)
        option(False, symbol("(").__fmap__(const(True))).__bind__(_coconut_partial(_marker, numbers)))  #158 (line in Coconut source)


#: fancyListSpec :: (Monad m, IsBlock il bl, IsInline il) => SyntaxSpec m il bl

fancyListSpec = SyntaxSpec(  #163 (line in Coconut source)
    syntaxBlockSpecs=[listItemSpec(bulletListMarker.__alt__(_fancy_marker)),])  #164 (line in Coconut source)


__all__ = [  #168 (line in Coconut source)
    "fancyListSpec",]  #169 (line in Coconut source)
