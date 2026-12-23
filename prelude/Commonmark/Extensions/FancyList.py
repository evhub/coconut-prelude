#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x410a003b

# Compiled with Coconut version 3.4.0-post_dev36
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
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)
import re as _re  #7 (line in Coconut source)

from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.do_notation import do  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Commonmark.Blocks import BlockParser  #12 (line in Coconut source)
from prelude.Commonmark.Blocks import bulletListMarker  #12 (line in Coconut source)
from prelude.Commonmark.Blocks import getParentListType  #12 (line in Coconut source)
from prelude.Commonmark.Blocks import listItemSpec  #12 (line in Coconut source)
from prelude.Commonmark.Syntax import SyntaxSpec  #13 (line in Coconut source)
from prelude.Commonmark.Tokens import LineEnd  #14 (line in Coconut source)
from prelude.Commonmark.Tokens import Spaces  #14 (line in Coconut source)
from prelude.Commonmark.TokParsers import anyTok  #15 (line in Coconut source)
from prelude.Commonmark.TokParsers import guard_  #15 (line in Coconut source)
from prelude.Commonmark.TokParsers import satisfyWord  #15 (line in Coconut source)
from prelude.Commonmark.TokParsers import symbol  #15 (line in Coconut source)
from prelude.Commonmark.Types import Decimal  #16 (line in Coconut source)
from prelude.Commonmark.Types import DelimiterType  #16 (line in Coconut source)
from prelude.Commonmark.Types import EnumeratorType  #16 (line in Coconut source)
from prelude.Commonmark.Types import ListType  #16 (line in Coconut source)
from prelude.Commonmark.Types import LowerAlpha  #16 (line in Coconut source)
from prelude.Commonmark.Types import LowerRoman  #16 (line in Coconut source)
from prelude.Commonmark.Types import OneParen  #16 (line in Coconut source)
from prelude.Commonmark.Types import OrderedList  #16 (line in Coconut source)
from prelude.Commonmark.Types import Period  #16 (line in Coconut source)
from prelude.Commonmark.Types import TwoParens  #16 (line in Coconut source)
from prelude.Commonmark.Types import UpperAlpha  #16 (line in Coconut source)
from prelude.Commonmark.Types import UpperRoman  #16 (line in Coconut source)
from prelude.Text.Parsec import choice  #30 (line in Coconut source)
from prelude.Text.Parsec import lazy  #30 (line in Coconut source)
from prelude.Text.Parsec import lookAhead  #30 (line in Coconut source)
from prelude.Text.Parsec import option  #30 (line in Coconut source)
from prelude.Text.Parsec import parserZero  #30 (line in Coconut source)
from prelude.Text.Parsec import try_  #30 (line in Coconut source)

_digits = {  #32 (line in Coconut source)
    "m": 1000,  #33 (line in Coconut source)
    "cm": 900,  #34 (line in Coconut source)
    "d": 500,  #35 (line in Coconut source)
    "cd": 400,  #36 (line in Coconut source)
    "c": 100,  #37 (line in Coconut source)
    "xc": 90,  #38 (line in Coconut source)
    "l": 50,  #39 (line in Coconut source)
    "xl": 40,  #40 (line in Coconut source)
    "x": 10,  #41 (line in Coconut source)
    "ix": 9,  #42 (line in Coconut source)
    "v": 5,  #43 (line in Coconut source)
    "iv": 4,  #44 (line in Coconut source)
    "i": 1}  #45 (line in Coconut source)

_roman = _re.compile("m*(cm)?d?(cd)?c*(xc)?l?(xl)?x*(ix)?v?(iv)?i*")  #48 (line in Coconut source)


def _from_roman(word: str) -> int:  #51 (line in Coconut source)
    """What a Roman numeral stands for, or 0 if it isn't one."""  #52 (line in Coconut source)
    return sum((_digits[digit[0]] for digit in _re.finditer("cm|cd|xc|xl|ix|iv|.", word))) if _roman.fullmatch(word) else 0  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_roman)  #51 (line in Coconut source)


if TYPE_CHECKING:  #56 (line in Coconut source)
    @_coconut_tco  #56 (line in Coconut source)
    def _number(kind: EnumeratorType) -> BlockParser[int]:  #56 (line in Coconut source)
        """A number of this type."""  #56 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Decimal, 'Decimal', 0)  # type: _coconut_matched_fields  #59 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, LowerAlpha, 'LowerAlpha', 0)  # type: _coconut_matched_fields  #61 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, UpperAlpha, 'UpperAlpha', 0)  # type: _coconut_matched_fields  #62 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, LowerRoman, 'LowerRoman', 0)  # type: _coconut_matched_fields  #63 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, UpperRoman, 'UpperRoman', 0)  # type: _coconut_matched_fields  #64 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Decimal, _coconut.typing.cast(Decimal, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #59 (line in Coconut source)
        if _coconut.is_instance(kind, _coconut_case_instance_0):  #59 (line in Coconut source)
            return satisfyWord(lambda word: word.isdecimal() and len(word) < 10).__fmap__(lambda tok: int(tok.tokContents))  #60 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(LowerAlpha, _coconut.typing.cast(LowerAlpha, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #61 (line in Coconut source)
        if _coconut.is_instance(kind, _coconut_case_instance_1):  #61 (line in Coconut source)
            return _letter(str.islower, "a")  #61 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(UpperAlpha, _coconut.typing.cast(UpperAlpha, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #62 (line in Coconut source)
        if _coconut.is_instance(kind, _coconut_case_instance_2):  #62 (line in Coconut source)
            return _letter(str.isupper, "A")  #62 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(LowerRoman, _coconut.typing.cast(LowerRoman, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #63 (line in Coconut source)
        if _coconut.is_instance(kind, _coconut_case_instance_3):  #63 (line in Coconut source)
            return _numeral(str.islower)  #63 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(UpperRoman, _coconut.typing.cast(UpperRoman, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #64 (line in Coconut source)
        if _coconut.is_instance(kind, _coconut_case_instance_4):  #64 (line in Coconut source)
            return _numeral(str.isupper)  #64 (line in Coconut source)


        raise _coconut.NotImplementedError  #56 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(kind: EnumeratorType) -> None:  #56 (line in Coconut source)
        if _coconut.isinstance(kind, _coconut.unhandled_data_type(Decimal, 0)[0] or Decimal) or _coconut.isinstance(kind, _coconut.unhandled_data_type(LowerAlpha, 0)[0] or LowerAlpha) or _coconut.isinstance(kind, _coconut.unhandled_data_type(UpperAlpha, 0)[0] or UpperAlpha) or _coconut.isinstance(kind, _coconut.unhandled_data_type(LowerRoman, 0)[0] or LowerRoman) or _coconut.isinstance(kind, _coconut.unhandled_data_type(UpperRoman, 0)[0] or UpperRoman):  #56 (line in Coconut source)
            pass  #56 (line in Coconut source)
        else:  #56 (line in Coconut source)
            _coconut.match_must_be_total(kind)  #56 (line in Coconut source)

else:  #56 (line in Coconut source)
    @_coconut_tco  #56 (line in Coconut source)
    @_coconut_match_params('1 kind', {"kind": 'EnumeratorType', "return": 'BlockParser[int]'})  #57 (line in Coconut source)
    def _number(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #56 (line in Coconut source)
        """A number of this type."""  #56 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #56 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #56 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #56 (line in Coconut source)
        if not _coconut_match_check_0:  #59 (line in Coconut source)
            if _coconut_match_args_len == 1:  #59 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #59 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Decimal):  #59 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Decimal, 'Decimal', 0)  # type: _coconut_matched_fields  #59 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #59 (line in Coconut source)
                        if not _coconut_match_kwargs:  #59 (line in Coconut source)
                            _coconut_match_check_0 = True  #59 (line in Coconut source)
            if _coconut_match_check_0:  #59 (line in Coconut source)

                return _coconut_tail_call_of(satisfyWord(lambda word: word.isdecimal() and len(word) < 10).__fmap__)(lambda tok: int(tok.tokContents))  #60 (line in Coconut source)

        if not _coconut_match_check_0:  #61 (line in Coconut source)
            if _coconut_match_args_len == 1:  #61 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #61 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, LowerAlpha):  #61 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, LowerAlpha, 'LowerAlpha', 0)  # type: _coconut_matched_fields  #61 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #61 (line in Coconut source)
                        if not _coconut_match_kwargs:  #61 (line in Coconut source)
                            _coconut_match_check_0 = True  #61 (line in Coconut source)
            if _coconut_match_check_0:  #61 (line in Coconut source)

                return _coconut_tail_call_of(_letter)(str.islower, "a")  #61 (line in Coconut source)

        if not _coconut_match_check_0:  #62 (line in Coconut source)
            if _coconut_match_args_len == 1:  #62 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #62 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, UpperAlpha):  #62 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, UpperAlpha, 'UpperAlpha', 0)  # type: _coconut_matched_fields  #62 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #62 (line in Coconut source)
                        if not _coconut_match_kwargs:  #62 (line in Coconut source)
                            _coconut_match_check_0 = True  #62 (line in Coconut source)
            if _coconut_match_check_0:  #62 (line in Coconut source)

                return _coconut_tail_call_of(_letter)(str.isupper, "A")  #62 (line in Coconut source)

        if not _coconut_match_check_0:  #63 (line in Coconut source)
            if _coconut_match_args_len == 1:  #63 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #63 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, LowerRoman):  #63 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, LowerRoman, 'LowerRoman', 0)  # type: _coconut_matched_fields  #63 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #63 (line in Coconut source)
                        if not _coconut_match_kwargs:  #63 (line in Coconut source)
                            _coconut_match_check_0 = True  #63 (line in Coconut source)
            if _coconut_match_check_0:  #63 (line in Coconut source)

                return _coconut_tail_call_of(_numeral)(str.islower)  #63 (line in Coconut source)

        if not _coconut_match_check_0:  #64 (line in Coconut source)
            if _coconut_match_args_len == 1:  #64 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #64 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, UpperRoman):  #64 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, UpperRoman, 'UpperRoman', 0)  # type: _coconut_matched_fields  #64 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #64 (line in Coconut source)
                        if not _coconut_match_kwargs:  #64 (line in Coconut source)
                            _coconut_match_check_0 = True  #64 (line in Coconut source)
            if _coconut_match_check_0:  #64 (line in Coconut source)

                return _coconut_tail_call_of(_numeral)(str.isupper)  #64 (line in Coconut source)



        if _coconut_match_check_0 is False:  #56 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _number:', _coconut_match_args, _coconut_match_kwargs)  #56 (line in Coconut source)




@_coconut_tco  #67 (line in Coconut source)
def _letter(has_case: _coconut.typing.Callable[[str], bool], first: str) -> BlockParser[int]:  #67 (line in Coconut source)
    return _coconut_tail_call_of(satisfyWord(lambda word: len(word) == 1 and word.isascii() and has_case(word)).__fmap__)(  #68 (line in Coconut source)
        lambda tok: ord(tok.tokContents) - ord(first) + 1)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_letter)  #67 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def _numeral(has_case: _coconut.typing.Callable[[str], bool]) -> BlockParser[int]:  #73 (line in Coconut source)
    return _coconut_tail_call_of(satisfyWord(lambda word: len(word) < 10 and has_case(word) and _from_roman(word.lower()) > 0).__fmap__)(  #74 (line in Coconut source)
        lambda tok: _from_roman(tok.tokContents.lower()))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_numeral)  #73 (line in Coconut source)


@do  #79 (line in Coconut source)
async def _with_kind(kind: EnumeratorType) -> BlockParser[(_coconut.typing.Tuple[int, EnumeratorType])]:  #80 (line in Coconut source)
    n = await _number(kind)  #81 (line in Coconut source)
    return pure((n, kind))  #82 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_kind)  #79 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def _ending(parens: bool) -> BlockParser[DelimiterType]:  #85 (line in Coconut source)
    if parens:  #86 (line in Coconut source)
        return _coconut_tail_call_of(symbol(")").__fmap__)(const(TwoParens()))  #86 (line in Coconut source)
    return _coconut_tail_call_of(choice)([  #86 (line in Coconut source)
        symbol(".").__fmap__(const(Period())), symbol(")").__fmap__(const(OneParen()))])  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ending)  #85 (line in Coconut source)


@do  #91 (line in Coconut source)
async def _marker(numbers: BlockParser[(_coconut.typing.Tuple[int, EnumeratorType])], parens: bool) -> BlockParser[ListType]:  #92 (line in Coconut source)
    """The rest of a marker, whose number is one of these."""  #93 (line in Coconut source)
    start, kind = await numbers  #94 (line in Coconut source)
    delimiter = await _ending(parens)  #95 (line in Coconut source)
    if delimiter == Period() and kind in (UpperRoman(), UpperAlpha()):  #96 (line in Coconut source)
# ("B. Russell" isn't a list)
        after = await lookAhead(anyTok)  #98 (line in Coconut source)
        await guard_(  #99 (line in Coconut source)
            (isinstance)(after.tokType, LineEnd) or (isinstance)(after.tokType, Spaces) and len(after.tokContents) > 1)  #100 (line in Coconut source)
    return pure(OrderedList(start, kind, delimiter))  #102 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_marker)  #91 (line in Coconut source)


@do  #105 (line in Coconut source)
async def _next_marker(kind: EnumeratorType, delimiter: DelimiterType) -> BlockParser[ListType]:  #106 (line in Coconut source)
    """A marker like those that a list already has."""  #107 (line in Coconut source)
    parens = delimiter == TwoParens()  #108 (line in Coconut source)
    if parens:  #109 (line in Coconut source)
        await symbol("(")  #110 (line in Coconut source)
    found = await _marker(_with_kind(kind), parens)  #111 (line in Coconut source)
    await guard_(T.cast(OrderedList, found).delimiter == delimiter)  #112 (line in Coconut source)
    return pure(found)  #113 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_marker)  #105 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def _only_one(word: str, kind: EnumeratorType) -> BlockParser[(_coconut.typing.Tuple[int, EnumeratorType])]:  #116 (line in Coconut source)
    return _coconut_tail_call_of(satisfyWord((_coconut_complex_partial(_coconut.operator.eq, {1: word}, 2, ()))).__fmap__)(const((1, kind)))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_only_one)  #116 (line in Coconut source)


@lazy  #120 (line in Coconut source)
@do  #121 (line in Coconut source)
async def _fancy_marker() -> BlockParser[ListType]:  #122 (line in Coconut source)
    parent = await getParentListType  #123 (line in Coconut source)
    _coconut_case_match_to_0 = parent  #124 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #125 (line in Coconut source)
    if TYPE_CHECKING:  #125 (line in Coconut source)
        _coconut_match_set_name_kind = _coconut_sentinel  #125 (line in Coconut source)
        _coconut_match_set_name_delimiter = _coconut_sentinel  #125 (line in Coconut source)
        kind = _coconut_sentinel  #125 (line in Coconut source)
        delimiter = _coconut_sentinel  #125 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #125 (line in Coconut source)
        _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #125 (line in Coconut source)
        if _coconut_match_temp_10 is not None:  #125 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_temp_10[0]  #125 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_11, OrderedList):  #125 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, OrderedList, 'OrderedList', 3)  # type: _coconut_matched_fields  #125 (line in Coconut source)
                if _coconut_match_temp_12 is not None:  #125 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_12[1]  #125 (line in Coconut source)
                    _coconut_match_set_name_delimiter = _coconut_match_temp_12[2]  #125 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #125 (line in Coconut source)
    if _coconut_case_match_check_0:  #125 (line in Coconut source)
        kind = _coconut_match_set_name_kind  #125 (line in Coconut source)
        delimiter = _coconut_match_set_name_delimiter  #125 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #125 (line in Coconut source)
        going_on = try_(_next_marker(kind, delimiter))  #125 (line in Coconut source)
    else:  #126 (line in Coconut source)
        going_on = parserZero  #126 (line in Coconut source)
# ("i" starts a list of Roman numerals, but goes on with one of letters)
    first = [_only_one("i", LowerRoman()), _only_one("I", UpperRoman())] if parent == nothing else []  #128 (line in Coconut source)
    numbers = choice([  #129 (line in Coconut source)
        _with_kind(Decimal()),  #130 (line in Coconut source)
        *first,  #131 (line in Coconut source)
        *map(_with_kind, [LowerAlpha(), UpperAlpha(), LowerRoman(), UpperRoman()])])  #132 (line in Coconut source)
    return going_on.__alt__(option(False, symbol("(").__fmap__(const(True))).__bind__(_coconut_partial(_marker, numbers)))  #134 (line in Coconut source)


#: fancyListSpec :: (Monad m, IsBlock il bl, IsInline il) => SyntaxSpec m il bl

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fancy_marker)  #120 (line in Coconut source)


fancyListSpec = SyntaxSpec(syntaxBlockSpecs=[listItemSpec(bulletListMarker.__alt__(_fancy_marker)),])  #138 (line in Coconut source)


__all__ = [  #141 (line in Coconut source)
    "fancyListSpec",]  #142 (line in Coconut source)
