#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc7fbb65d

# Compiled with Coconut version 3.4.0-post_dev6
# This file was compiled from ../../prelude-source/tests/test_parsec.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Text.Parsec and Text.Parsec.Expr."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev6', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



import sys  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #4 (line in Coconut source)

from prelude.base.classes import pure  #6 (line in Coconut source)
from prelude.base.types import Just  #7 (line in Coconut source)
from prelude.base.types import nothing  #7 (line in Coconut source)
from prelude.base.types import Left  #7 (line in Coconut source)
from prelude.base.types import Right  #7 (line in Coconut source)
from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.Text.Parsec import parse  #9 (line in Coconut source)
from prelude.Text.Parsec import runParser  #9 (line in Coconut source)
from prelude.Text.Parsec import char  #9 (line in Coconut source)
from prelude.Text.Parsec import string  #9 (line in Coconut source)
from prelude.Text.Parsec import string_  #9 (line in Coconut source)
from prelude.Text.Parsec import digit  #9 (line in Coconut source)
from prelude.Text.Parsec import letter  #9 (line in Coconut source)
from prelude.Text.Parsec import spaces  #9 (line in Coconut source)
from prelude.Text.Parsec import many  #9 (line in Coconut source)
from prelude.Text.Parsec import many1  #9 (line in Coconut source)
from prelude.Text.Parsec import sepBy  #9 (line in Coconut source)
from prelude.Text.Parsec import sepEndBy  #9 (line in Coconut source)
from prelude.Text.Parsec import between  #9 (line in Coconut source)
from prelude.Text.Parsec import try_  #9 (line in Coconut source)
from prelude.Text.Parsec import eof  #9 (line in Coconut source)
from prelude.Text.Parsec import lazy  #9 (line in Coconut source)
from prelude.Text.Parsec import oneOf  #9 (line in Coconut source)
from prelude.Text.Parsec import noneOf  #9 (line in Coconut source)
from prelude.Text.Parsec import anyChar  #9 (line in Coconut source)
from prelude.Text.Parsec import option  #9 (line in Coconut source)
from prelude.Text.Parsec import optionMaybe  #9 (line in Coconut source)
from prelude.Text.Parsec import choice  #9 (line in Coconut source)
from prelude.Text.Parsec import count  #9 (line in Coconut source)
from prelude.Text.Parsec import chainl1  #9 (line in Coconut source)
from prelude.Text.Parsec import chainr1  #9 (line in Coconut source)
from prelude.Text.Parsec import manyTill  #9 (line in Coconut source)
from prelude.Text.Parsec import notFollowedBy  #9 (line in Coconut source)
from prelude.Text.Parsec import lookAhead  #9 (line in Coconut source)
from prelude.Text.Parsec import getPosition  #9 (line in Coconut source)
from prelude.Text.Parsec import getState  #9 (line in Coconut source)
from prelude.Text.Parsec import modifyState  #9 (line in Coconut source)
from prelude.Text.Parsec import sourceLine  #9 (line in Coconut source)
from prelude.Text.Parsec import sourceColumn  #9 (line in Coconut source)
from prelude.Text.Parsec import skipMany1  #9 (line in Coconut source)
from prelude.Text.Parsec import endBy  #9 (line in Coconut source)
from prelude.Text.Parsec import unexpected  #9 (line in Coconut source)
from prelude.Text.Parsec import parserFail  #9 (line in Coconut source)
from prelude.Text.Parsec import _coconut_op_U3c_U3f_U3e  #48 (line in Coconut source)
from prelude.Text.Parsec.Language import haskellDef  #49 (line in Coconut source)
from prelude.Text.Parsec.Language import javaStyle  #49 (line in Coconut source)
from prelude.Text.Parsec.Token import makeTokenParser  #50 (line in Coconut source)
from prelude.Text.Parsec.Expr import buildExpressionParser  #51 (line in Coconut source)
from prelude.Text.Parsec.Expr import Infix  #51 (line in Coconut source)
from prelude.Text.Parsec.Expr import Prefix  #51 (line in Coconut source)
from prelude.Text.Parsec.Expr import Postfix  #51 (line in Coconut source)
from prelude.Text.Parsec.Expr import AssocLeft  #51 (line in Coconut source)
from prelude.Text.Parsec.Expr import AssocRight  #51 (line in Coconut source)
from prelude.Text.Parsec.Expr import AssocNone  #51 (line in Coconut source)
from prelude import _coconut_op_U3c_U7c_U3e  #52 (line in Coconut source)
from prelude import _coconut_op_U3c_U24_U3e  #52 (line in Coconut source)
from prelude import _coconut_op_U2a_U3e  #52 (line in Coconut source)
from prelude import _coconut_op_U3c_U2a  #52 (line in Coconut source)


def ok(p: T.Any, s: str) -> T.Any:  #55 (line in Coconut source)
    _coconut_case_match_to_0 = parse(p, "", s)  #56 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #57 (line in Coconut source)
    if TYPE_CHECKING:  #57 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #57 (line in Coconut source)
        _coconut_match_temp_0 = False  # type: _coconut.bool  #57 (line in Coconut source)
        x = _coconut_sentinel  #57 (line in Coconut source)
    _coconut_match_temp_1 = Right  #57 (line in Coconut source)
    if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, _coconut_match_temp_1)):  #57 (line in Coconut source)
        _coconut_match_temp_2 = _coconut.getattr(_coconut_match_temp_1, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_1)  #57 (line in Coconut source)
        _coconut_case_match_check_0 = True  #57 (line in Coconut source)
    if _coconut_case_match_check_0:  #57 (line in Coconut source)
        _coconut_case_match_check_0 = False  #57 (line in Coconut source)
        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #57 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #57 (line in Coconut source)
            if _coconut_match_temp_2:  #57 (line in Coconut source)
                if TYPE_CHECKING:  #57 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_case_match_to_0  #57 (line in Coconut source)
                else:  #57 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #57 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_3) >= 1:  #57 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3[0]  #57 (line in Coconut source)
                    _coconut_match_temp_4 = (_coconut.len(_coconut_match_temp_3) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_3) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_3[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_3) == 1  #57 (line in Coconut source)
                    if _coconut_match_temp_4:  #57 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #57 (line in Coconut source)
            if _coconut_case_match_check_0:  #57 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #57 (line in Coconut source)
                    x = _coconut_match_set_name_x  #57 (line in Coconut source)

        if not _coconut_case_match_check_0:  #57 (line in Coconut source)
            if not _coconut_match_temp_2:  #57 (line in Coconut source)
                if TYPE_CHECKING:  #57 (line in Coconut source)
                    assert _coconut.isinstance(_coconut_case_match_to_0, Right)  #57 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_self_match(Right, _coconut_case_match_to_0)  #57 (line in Coconut source)
                else:  #57 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_self_match(Right, _coconut_case_match_to_0)  #57 (line in Coconut source)
                _coconut_case_match_check_0 = True  #57 (line in Coconut source)
            if _coconut_case_match_check_0:  #57 (line in Coconut source)
                _coconut_case_match_check_0 = False  #57 (line in Coconut source)
                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #57 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #57 (line in Coconut source)
                    if _coconut_match_temp_0:  #57 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_case_match_to_0  #57 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #57 (line in Coconut source)
                    if _coconut_case_match_check_0:  #57 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #57 (line in Coconut source)
                            x = _coconut_match_set_name_x  #57 (line in Coconut source)

                if not _coconut_case_match_check_0:  #57 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #57 (line in Coconut source)
                    if not _coconut_match_temp_0:  #57 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut.getattr(Right, '__match_args__', ())  # type: _coconut.typing.Any  #57 (line in Coconut source)
                        if _coconut_type(_coconut_match_temp_5) is not _coconut.tuple:  #57 (line in Coconut source)
                            raise _coconut.TypeError("Right.__match_args__ must be a tuple")  #57 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_5) < 1:  #57 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Right' only supports %s)" % (_coconut.len(_coconut_match_temp_5),))  #57 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_5[0], _coconut_sentinel)  #57 (line in Coconut source)
                        if _coconut_match_temp_6 is not _coconut_sentinel:  #57 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_6  #57 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #57 (line in Coconut source)
                    if _coconut_case_match_check_0:  #57 (line in Coconut source)
                        if _coconut_match_set_name_x is not _coconut_sentinel:  #57 (line in Coconut source)
                            x = _coconut_match_set_name_x  #57 (line in Coconut source)




    if _coconut_case_match_check_0 is True:  #57 (line in Coconut source)
        return x  #58 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #59 (line in Coconut source)
        if TYPE_CHECKING:  #59 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #59 (line in Coconut source)
            _coconut_match_temp_7 = False  # type: _coconut.bool  #59 (line in Coconut source)
            e = _coconut_sentinel  #59 (line in Coconut source)
        _coconut_match_temp_8 = Left  #59 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, _coconut_match_temp_8)):  #59 (line in Coconut source)
            _coconut_match_temp_9 = _coconut.getattr(_coconut_match_temp_8, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_8)  #59 (line in Coconut source)
            _coconut_case_match_check_0 = True  #59 (line in Coconut source)
        if _coconut_case_match_check_0:  #59 (line in Coconut source)
            _coconut_case_match_check_0 = False  #59 (line in Coconut source)
            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #59 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_sentinel  #59 (line in Coconut source)
                if _coconut_match_temp_9:  #59 (line in Coconut source)
                    if TYPE_CHECKING:  #59 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_case_match_to_0  #59 (line in Coconut source)
                    else:  #59 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #59 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_10) >= 1:  #59 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_10[0]  #59 (line in Coconut source)
                        _coconut_match_temp_11 = (_coconut.len(_coconut_match_temp_10) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_10) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_10[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_10) == 1  #59 (line in Coconut source)
                        if _coconut_match_temp_11:  #59 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #59 (line in Coconut source)
                if _coconut_case_match_check_0:  #59 (line in Coconut source)
                    if _coconut_match_set_name_e is not _coconut_sentinel:  #59 (line in Coconut source)
                        e = _coconut_match_set_name_e  #59 (line in Coconut source)

            if not _coconut_case_match_check_0:  #59 (line in Coconut source)
                if not _coconut_match_temp_9:  #59 (line in Coconut source)
                    if TYPE_CHECKING:  #59 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_0, Left)  #59 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_self_match(Left, _coconut_case_match_to_0)  #59 (line in Coconut source)
                    else:  #59 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_self_match(Left, _coconut_case_match_to_0)  #59 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #59 (line in Coconut source)
                if _coconut_case_match_check_0:  #59 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #59 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #59 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_sentinel  #59 (line in Coconut source)
                        if _coconut_match_temp_7:  #59 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_case_match_to_0  #59 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #59 (line in Coconut source)
                        if _coconut_case_match_check_0:  #59 (line in Coconut source)
                            if _coconut_match_set_name_e is not _coconut_sentinel:  #59 (line in Coconut source)
                                e = _coconut_match_set_name_e  #59 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #59 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_sentinel  #59 (line in Coconut source)
                        if not _coconut_match_temp_7:  #59 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut.getattr(Left, '__match_args__', ())  # type: _coconut.typing.Any  #59 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_12) is not _coconut.tuple:  #59 (line in Coconut source)
                                raise _coconut.TypeError("Left.__match_args__ must be a tuple")  #59 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_12) < 1:  #59 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Left' only supports %s)" % (_coconut.len(_coconut_match_temp_12),))  #59 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_12[0], _coconut_sentinel)  #59 (line in Coconut source)
                            if _coconut_match_temp_13 is not _coconut_sentinel:  #59 (line in Coconut source)
                                _coconut_match_set_name_e = _coconut_match_temp_13  #59 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #59 (line in Coconut source)
                        if _coconut_case_match_check_0:  #59 (line in Coconut source)
                            if _coconut_match_set_name_e is not _coconut_sentinel:  #59 (line in Coconut source)
                                e = _coconut_match_set_name_e  #59 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #59 (line in Coconut source)
            raise AssertionError(str(e))  #60 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #56 (line in Coconut source)
        if TYPE_CHECKING:  #56 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #56 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Right):  #56 (line in Coconut source)
                _coconut.match_already_handled()  #56 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_0, Left):  #56 (line in Coconut source)
                _coconut.match_already_handled()  #56 (line in Coconut source)
            else:  #56 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #56 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #56 (line in Coconut source)

    raise TypeError("not an Either")  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ok)  #55 (line in Coconut source)


def err(p: T.Any, s: str, name: str="") -> str:  #64 (line in Coconut source)
    _coconut_case_match_to_1 = parse(p, name, s)  #65 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #66 (line in Coconut source)
    if TYPE_CHECKING:  #66 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #66 (line in Coconut source)
        _coconut_match_temp_14 = False  # type: _coconut.bool  #66 (line in Coconut source)
        e = _coconut_sentinel  #66 (line in Coconut source)
    _coconut_match_temp_15 = Left  #66 (line in Coconut source)
    if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, _coconut_match_temp_15)):  #66 (line in Coconut source)
        _coconut_match_temp_16 = _coconut.getattr(_coconut_match_temp_15, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_15)  #66 (line in Coconut source)
        _coconut_case_match_check_1 = True  #66 (line in Coconut source)
    if _coconut_case_match_check_1:  #66 (line in Coconut source)
        _coconut_case_match_check_1 = False  #66 (line in Coconut source)
        if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #66 (line in Coconut source)
            _coconut_match_set_name_e = _coconut_sentinel  #66 (line in Coconut source)
            if _coconut_match_temp_16:  #66 (line in Coconut source)
                if TYPE_CHECKING:  #66 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_case_match_to_1  #66 (line in Coconut source)
                else:  #66 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_tuple_getitem(_coconut_case_match_to_1, _coconut_all_fields)  #66 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_17) >= 1:  #66 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_17[0]  #66 (line in Coconut source)
                    _coconut_match_temp_18 = (_coconut.len(_coconut_match_temp_17) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_17) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_match_temp_17[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_match_temp_17) == 1  #66 (line in Coconut source)
                    if _coconut_match_temp_18:  #66 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #66 (line in Coconut source)
            if _coconut_case_match_check_1:  #66 (line in Coconut source)
                if _coconut_match_set_name_e is not _coconut_sentinel:  #66 (line in Coconut source)
                    e = _coconut_match_set_name_e  #66 (line in Coconut source)

        if not _coconut_case_match_check_1:  #66 (line in Coconut source)
            if not _coconut_match_temp_16:  #66 (line in Coconut source)
                if TYPE_CHECKING:  #66 (line in Coconut source)
                    assert _coconut.isinstance(_coconut_case_match_to_1, Left)  #66 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_self_match(Left, _coconut_case_match_to_1)  #66 (line in Coconut source)
                else:  #66 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_self_match(Left, _coconut_case_match_to_1)  #66 (line in Coconut source)
                _coconut_case_match_check_1 = True  #66 (line in Coconut source)
            if _coconut_case_match_check_1:  #66 (line in Coconut source)
                _coconut_case_match_check_1 = False  #66 (line in Coconut source)
                if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #66 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_sentinel  #66 (line in Coconut source)
                    if _coconut_match_temp_14:  #66 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_case_match_to_1  #66 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #66 (line in Coconut source)
                    if _coconut_case_match_check_1:  #66 (line in Coconut source)
                        if _coconut_match_set_name_e is not _coconut_sentinel:  #66 (line in Coconut source)
                            e = _coconut_match_set_name_e  #66 (line in Coconut source)

                if not _coconut_case_match_check_1:  #66 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_sentinel  #66 (line in Coconut source)
                    if not _coconut_match_temp_14:  #66 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut.getattr(Left, '__match_args__', ())  # type: _coconut.typing.Any  #66 (line in Coconut source)
                        if _coconut_type(_coconut_match_temp_19) is not _coconut.tuple:  #66 (line in Coconut source)
                            raise _coconut.TypeError("Left.__match_args__ must be a tuple")  #66 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_19) < 1:  #66 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Left' only supports %s)" % (_coconut.len(_coconut_match_temp_19),))  #66 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_19[0], _coconut_sentinel)  #66 (line in Coconut source)
                        if _coconut_match_temp_20 is not _coconut_sentinel:  #66 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_20  #66 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #66 (line in Coconut source)
                    if _coconut_case_match_check_1:  #66 (line in Coconut source)
                        if _coconut_match_set_name_e is not _coconut_sentinel:  #66 (line in Coconut source)
                            e = _coconut_match_set_name_e  #66 (line in Coconut source)




    if _coconut_case_match_check_1 is True:  #66 (line in Coconut source)
        return str(e)  #67 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #68 (line in Coconut source)
        if TYPE_CHECKING:  #68 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #68 (line in Coconut source)
            _coconut_match_temp_21 = False  # type: _coconut.bool  #68 (line in Coconut source)
            x = _coconut_sentinel  #68 (line in Coconut source)
        _coconut_match_temp_22 = Right  #68 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, _coconut_match_temp_22)):  #68 (line in Coconut source)
            _coconut_match_temp_23 = _coconut.getattr(_coconut_match_temp_22, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_22)  #68 (line in Coconut source)
            _coconut_case_match_check_1 = True  #68 (line in Coconut source)
        if _coconut_case_match_check_1:  #68 (line in Coconut source)
            _coconut_case_match_check_1 = False  #68 (line in Coconut source)
            if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #68 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #68 (line in Coconut source)
                if _coconut_match_temp_23:  #68 (line in Coconut source)
                    if TYPE_CHECKING:  #68 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_case_match_to_1  #68 (line in Coconut source)
                    else:  #68 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_tuple_getitem(_coconut_case_match_to_1, _coconut_all_fields)  #68 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_24) >= 1:  #68 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_24[0]  #68 (line in Coconut source)
                        _coconut_match_temp_25 = (_coconut.len(_coconut_match_temp_24) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_24) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_match_temp_24[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_match_temp_24) == 1  #68 (line in Coconut source)
                        if _coconut_match_temp_25:  #68 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #68 (line in Coconut source)
                if _coconut_case_match_check_1:  #68 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #68 (line in Coconut source)
                        x = _coconut_match_set_name_x  #68 (line in Coconut source)

            if not _coconut_case_match_check_1:  #68 (line in Coconut source)
                if not _coconut_match_temp_23:  #68 (line in Coconut source)
                    if TYPE_CHECKING:  #68 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_1, Right)  #68 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_self_match(Right, _coconut_case_match_to_1)  #68 (line in Coconut source)
                    else:  #68 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_self_match(Right, _coconut_case_match_to_1)  #68 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #68 (line in Coconut source)
                if _coconut_case_match_check_1:  #68 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #68 (line in Coconut source)
                    if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #68 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #68 (line in Coconut source)
                        if _coconut_match_temp_21:  #68 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_case_match_to_1  #68 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #68 (line in Coconut source)
                        if _coconut_case_match_check_1:  #68 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #68 (line in Coconut source)
                                x = _coconut_match_set_name_x  #68 (line in Coconut source)

                    if not _coconut_case_match_check_1:  #68 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #68 (line in Coconut source)
                        if not _coconut_match_temp_21:  #68 (line in Coconut source)
                            _coconut_match_temp_26 = _coconut.getattr(Right, '__match_args__', ())  # type: _coconut.typing.Any  #68 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_26) is not _coconut.tuple:  #68 (line in Coconut source)
                                raise _coconut.TypeError("Right.__match_args__ must be a tuple")  #68 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_26) < 1:  #68 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Right' only supports %s)" % (_coconut.len(_coconut_match_temp_26),))  #68 (line in Coconut source)
                            _coconut_match_temp_27 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_26[0], _coconut_sentinel)  #68 (line in Coconut source)
                            if _coconut_match_temp_27 is not _coconut_sentinel:  #68 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_27  #68 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #68 (line in Coconut source)
                        if _coconut_case_match_check_1:  #68 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #68 (line in Coconut source)
                                x = _coconut_match_set_name_x  #68 (line in Coconut source)




        if _coconut_case_match_check_1 is True:  #68 (line in Coconut source)
            raise AssertionError("expected a parse error, got {_coconut_format_0!r}".format(_coconut_format_0=(x)))  #69 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #65 (line in Coconut source)
        if TYPE_CHECKING:  #65 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #65 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Left):  #65 (line in Coconut source)
                _coconut.match_already_handled()  #65 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_1, Right):  #65 (line in Coconut source)
                _coconut.match_already_handled()  #65 (line in Coconut source)
            else:  #65 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #65 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #65 (line in Coconut source)

    raise TypeError("not an Either")  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(err)  #64 (line in Coconut source)


number = (_coconut_op_U3c_U3f_U3e)(((_coconut_op_U3c_U24_U3e)((_coconut_base_compose("".join, (int, 0, False))), many1(digit))), "number")  #73 (line in Coconut source)


def test_parsec_basics() -> None:  #76 (line in Coconut source)
    assert ok((_coconut_op_U3c_U2a)(sepBy(number, char(",")), eof), "1,22,333") == [1, 22, 333]  #77 (line in Coconut source)
    assert ok(many(letter), "abc1") == ["a", "b", "c"]  #78 (line in Coconut source)
    assert ok((_coconut_op_U3c_U7c_U3e)(string("let"), string("in")), "in") == "in"  #79 (line in Coconut source)
    assert ok(between(char("("), char(")"), number), "(42)") == 42  #80 (line in Coconut source)
    assert ok(option(0, number), "x") == 0  #81 (line in Coconut source)
    assert ok(optionMaybe(number), "7") == Just(7)  #82 (line in Coconut source)
    assert ok(optionMaybe(number), "") == nothing  #83 (line in Coconut source)
    assert ok(choice([string("a"), string("b")]), "b") == "b"  #84 (line in Coconut source)
    assert ok(count(3, anyChar), "abcd") == ["a", "b", "c"]  #85 (line in Coconut source)
    assert ok(manyTill(anyChar, try_(string("-->"))), "ab-c-->") == ["a", "b", "-", "c"]  #86 (line in Coconut source)
    assert ok(sepEndBy(number, char(";")), "1;2;") == [1, 2]  #87 (line in Coconut source)
    assert ok(endBy(number, char(";")), "1;2;") == [1, 2]  #88 (line in Coconut source)
    assert ok((_coconut_op_U2a_U3e)(lookAhead(string("ab")), string("abc")), "abc") == "abc"  #89 (line in Coconut source)
    assert ok((many)(noneOf("\"")), "ab\"") == ["a", "b"]  #90 (line in Coconut source)
    assert ok((many1)(oneOf("xyz")), "zyxa") == ["z", "y", "x"]  #91 (line in Coconut source)
    assert ok((_coconut_op_U2a_U3e)(skipMany1(char(" ")), number), "   5") == 5  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parsec_basics)  #76 (line in Coconut source)


def test_parsec_do_notation() -> None:  #95 (line in Coconut source)
    @do  #96 (line in Coconut source)
    def assignment() -> T.Generator[T.Any, T.Any, T.Any]:  #97 (line in Coconut source)
        name = yield many1(letter)  #98 (line in Coconut source)
        yield (_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(spaces, char("=")), spaces)  #99 (line in Coconut source)
        value = yield number  #100 (line in Coconut source)
        return (str("".join(name)), value)  #101 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(assignment, None, {"T": lambda: T})  #96 (line in Coconut source)


    assert ok(sepBy(assignment(), (_coconut_op_U2a_U3e)(char(";"), spaces)), "x = 1; yy=22") == [("x", 1), ("yy", 22)]  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parsec_do_notation)  #95 (line in Coconut source)


def test_parsec_errors() -> None:  #106 (line in Coconut source)
    p = (_coconut_op_U3c_U2a)(sepBy(number, char(",")), eof)  #107 (line in Coconut source)
    assert err(p, "1,x", "input") == '"input" (line 1, column 3):\nunexpected "x"\nexpecting number'  #108 (line in Coconut source)
    assert err(p, "1;", "") == '(line 1, column 2):\nunexpected \';\'\nexpecting digit, "," or end of input'  #109 (line in Coconut source)
    assert err(number, "") == "(line 1, column 1):\nunexpected end of input\nexpecting number"  #110 (line in Coconut source)
    assert err((_coconut_op_U2a_U3e)(char("a"), char("b")), "a\n\tc") == '(line 1, column 2):\nunexpected "\\n"\nexpecting "b"'  #111 (line in Coconut source)
    assert err((_coconut_op_U3c_U7c_U3e)((_coconut_op_U2a_U3e)(string("ab"), char("x")), pure("y")), "abc") == '(line 1, column 3):\nunexpected "c"\nexpecting "x"'  #112 (line in Coconut source)
    assert (err((_coconut_op_U2a_U3e)(many(char(" ")), ((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(char("\n"), char("\t")), char("x")))), "  \n\ty") == '(line 2, column 9):\nunexpected "y"\nexpecting "x"')  #113 (line in Coconut source)
    assert err((_coconut_op_U3c_U3f_U3e)(unexpected("thing"), "other"), "") == "(line 1, column 1):\nunexpected thing\nexpecting other"  #117 (line in Coconut source)
    assert err(eof, "z") == "(line 1, column 1):\nunexpected 'z'\nexpecting end of input"  #118 (line in Coconut source)
    assert err(parserFail("custom"), "") == "(line 1, column 1):\ncustom"  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parsec_errors)  #106 (line in Coconut source)


def test_parsec_committed_choice_and_try() -> None:  #122 (line in Coconut source)
# string consumes "le" before failing, so <|> doesn't try the second branch
    assert "unexpected" in err((_coconut_op_U3c_U7c_U3e)(string("let"), string("lex")), "lex")  #124 (line in Coconut source)
    assert ok((_coconut_op_U3c_U7c_U3e)(try_(string("let")), string("lex")), "lex") == "lex"  #125 (line in Coconut source)
    assert ok((_coconut_op_U3c_U7c_U3e)(string_("let"), string("lex")), "lex") == "lex"  #126 (line in Coconut source)
    keyword = (lambda s: try_((_coconut_op_U3c_U2a)(string(s), notFollowedBy(letter))))  #127 (line in Coconut source)
    assert ok((_coconut_op_U3c_U7c_U3e)(keyword("let"), ((_coconut_op_U3c_U24_U3e)(("".join), many1(letter)))), "lets") == "lets"  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parsec_committed_choice_and_try)  #122 (line in Coconut source)


def test_parsec_state_and_position() -> None:  #131 (line in Coconut source)
    @do  #132 (line in Coconut source)
    def counted() -> T.Generator[T.Any, T.Any, T.Any]:  #133 (line in Coconut source)
        yield many((_coconut_op_U2a_U3e)(char("a"), modifyState((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))))  #134 (line in Coconut source)
        pos = yield getPosition  #135 (line in Coconut source)
        n = yield getState  #136 (line in Coconut source)
        return (n, sourceLine(pos), sourceColumn(pos))  #137 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(counted, None, {"T": lambda: T})  #132 (line in Coconut source)


    assert runParser(counted(), 0, "", "aaa") == Right((3, 1, 4))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parsec_state_and_position)  #131 (line in Coconut source)


def test_parsec_chains_and_expressions() -> None:  #142 (line in Coconut source)
    sym = (lambda s: (_coconut_op_U3c_U2a)(string(s), spaces))  #143 (line in Coconut source)
    num = (_coconut_op_U3c_U2a)(number, spaces)  #144 (line in Coconut source)
    assert ok(chainl1(num, (_coconut_op_U2a_U3e)(sym("-"), pure((_coconut_minus)))), "10 - 3 - 2") == 5  #145 (line in Coconut source)
    assert ok(chainr1(num, (_coconut_op_U2a_U3e)(sym("^"), pure((_coconut.operator.pow)))), "2 ^ 3 ^ 2") == 512  #146 (line in Coconut source)

    @_coconut_tco  #148 (line in Coconut source)
    def binary(s: str, f: T.Any, assoc: T.Any) -> Infix:  #148 (line in Coconut source)
        return _coconut_tail_call_of(Infix)((_coconut_op_U2a_U3e)(sym(s), pure(f)), assoc)  #148 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(binary, None, {"str": lambda: str, "T": lambda: T, "Infix": lambda: Infix})  #148 (line in Coconut source)


    table = [[Prefix((_coconut_op_U2a_U3e)(sym("-"), pure((_coconut_minus)))),], [Postfix((_coconut_op_U2a_U3e)(sym("!"), pure(lambda n: n * 10))),], [binary("^", (_coconut.operator.pow), AssocRight()),], [binary("*", (_coconut.operator.mul), AssocLeft()), binary("/", (_coconut.operator.floordiv), AssocLeft())], [binary("+", (_coconut.operator.add), AssocLeft()), binary("-", (_coconut_minus), AssocLeft())], [binary("==", (_coconut.operator.eq), AssocNone()),]]  #150 (line in Coconut source)
    expr = buildExpressionParser(table, lazy(lambda: term))  #158 (line in Coconut source)
    term = (_coconut_op_U3c_U7c_U3e)(between(sym("("), sym(")"), expr), num)  #159 (line in Coconut source)
    whole = (_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(spaces, expr), eof)  #160 (line in Coconut source)
    assert ok(whole, "1 + 2 * -3") == -5  #161 (line in Coconut source)
    assert ok(whole, " (1 + 2) * 3 ^ 2 ^ 1 ") == 27  #162 (line in Coconut source)
    assert ok(whole, "2! - 1") == 19  #163 (line in Coconut source)
    assert ok(whole, "7 - 2 - 1 == 4") is True  #164 (line in Coconut source)
    assert "ambiguous use of a non associative operator" in err(whole, "1 == 1 == 1")  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parsec_chains_and_expressions)  #142 (line in Coconut source)


def test_parsec_stack_safety() -> None:  #168 (line in Coconut source)
    limit = sys.getrecursionlimit()  #169 (line in Coconut source)
    sys.setrecursionlimit(400)  #170 (line in Coconut source)
    try:  #171 (line in Coconut source)
        assert len(ok(many(char("a")), "a" * 20000)) == 20000  #172 (line in Coconut source)
        assert ok(sepBy(number, char(",")), ",".join(["1",] * 5000)) == [1,] * 5000  #173 (line in Coconut source)
        nested = lazy(lambda: (_coconut_op_U3c_U7c_U3e)(between(char("("), char(")"), nested), pure(0)))  #174 (line in Coconut source)
        assert ok((_coconut_op_U3c_U2a)(nested, eof), "(" * 3000 + ")" * 3000) == 0  #175 (line in Coconut source)
        assert ok(chainl1(number, (_coconut_op_U2a_U3e)(char("+"), pure((_coconut.operator.add)))), "+".join(["1",] * 5000)) == 5000  #176 (line in Coconut source)
    finally:  #177 (line in Coconut source)
        sys.setrecursionlimit(limit)  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parsec_stack_safety)  #168 (line in Coconut source)


def test_parsec_token() -> None:  #181 (line in Coconut source)
    lexer = makeTokenParser(haskellDef)  #182 (line in Coconut source)
    whole = (lambda p: (_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(lexer.whiteSpace, p), eof))  #183 (line in Coconut source)
    assert ok(whole(lexer.parens(lexer.commaSep(lexer.integer))), "( 1, -2 {- two {- nested -} -}, 3 ) -- end") == [1, -2, 3]  #184 (line in Coconut source)
    assert ok(whole(lexer.identifier), "foo'") == "foo'"  #187 (line in Coconut source)
    assert "unexpected reserved word \"let\"" in err(whole(lexer.identifier), "let")  #188 (line in Coconut source)
    assert ok(whole(lexer.reserved("let")), "let ") == ()  #189 (line in Coconut source)
    assert err(whole(lexer.reserved("let")), "lets") == "(line 1, column 5):\nunexpected 's'\nexpecting end of \"let\""  #190 (line in Coconut source)
    assert ok(whole(lexer.operator), "<+>") == "<+>"  #191 (line in Coconut source)
    assert "reserved operator" in err(whole(lexer.operator), "->")  #192 (line in Coconut source)
    assert ok(whole(lexer.stringLiteral), r'"a\nb\"c\65\x41\&d\   \e"') == 'a\nb"cAAde'  #193 (line in Coconut source)
    assert ok(whole(lexer.charLiteral), r"'\t'") == "\t"  #194 (line in Coconut source)
    assert ok(whole(lexer.naturalOrFloat), "3.5e2") == Right(350.0)  #195 (line in Coconut source)
    assert ok(whole(lexer.naturalOrFloat), "0x1F") == Left(31)  #196 (line in Coconut source)
    assert ok(whole(lexer.natural), "0o17") == 15  #197 (line in Coconut source)
    assert ok(whole(lexer.brackets(lexer.semiSep1(lexer.natural))), "[1; 2]") == [1, 2]  #198 (line in Coconut source)
    java = makeTokenParser(javaStyle._replace(reservedNames=["class",]))  #199 (line in Coconut source)
    assert ok((_coconut_op_U2a_U3e)(java.whiteSpace, java.reserved("class")), "/* c */ CLASS") == ()  #200 (line in Coconut source)
    assert "reserved word" in err(java.identifier, "Class")  #201 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parsec_token)  #181 (line in Coconut source)
