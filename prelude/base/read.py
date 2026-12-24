#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5aaeb62e

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/base/read.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
The Read type class: parsing values from Haskell syntax.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)
from collections.abc import Mapping as _Mapping  #6 (line in Coconut source)
from collections.abc import Set as _Set  #6 (line in Coconut source)
from fractions import Fraction as _Fraction  #7 (line in Coconut source)

from prelude.base.instances import defines  #9 (line in Coconut source)
from prelude.base.instances import method  #9 (line in Coconut source)
from prelude.base.deriving import _constructors_named  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.base.deriving import Read  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.base.deriving import readable_infix_constructors  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.typevars import TypeForm  #13 (line in Coconut source)
from prelude.util import field_types  #14 (line in Coconut source)
from prelude.util import type_parts  #14 (line in Coconut source)
from prelude.util import unalias  #14 (line in Coconut source)


#: type ReadS a = String -> [(a, String)]
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #18 (line in Coconut source)
if TYPE_CHECKING:  #18 (line in Coconut source)
    ReadS = _coconut.TypeAliasType("ReadS", '_coconut.typing.Callable[[str], _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_0, str])]]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    ReadS = _coconut_type_alias('ReadS', '_coconut.typing.Callable[[str], _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_0, str])]]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #18 (line in Coconut source)



# Lexing:

_single_chars = ",;()[]{}_`"  #23 (line in Coconut source)
_symbol_chars = "!@#$%&*+./<=>?\\^|:-~"  #24 (line in Coconut source)


def _is_id_char(c: str) -> bool:  #27 (line in Coconut source)
    return c.isalnum() or c in "_'"  #28 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_id_char)  #27 (line in Coconut source)


def _span(pred: _coconut.typing.Callable[[str], bool], s: str) -> (_coconut.typing.Tuple[str, str]):  #31 (line in Coconut source)
    _coconut_where_n_0 = (  #33 (line in Coconut source)
        (len)(  #37 (line in Coconut source)
        (tuple)(  #36 (line in Coconut source)
        (takewhile)(pred, s))))  #35 (line in Coconut source)


    return (s[:_coconut_where_n_0], s[_coconut_where_n_0:])  #32 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_span)  #31 (line in Coconut source)


def lexDigits(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #41 (line in Coconut source)
    """
    import Numeric
    lexDigits :: ReadS String
    """  #45 (line in Coconut source)
    _coconut_where_ds_0, _coconut_where_rest_0 = _span(((lambda _coconut_obj: _coconut_obj.isdigit()) if TYPE_CHECKING else _coconut.operator.methodcaller("isdigit")), s)  #47 (line in Coconut source)


    return [(_coconut_where_ds_0, _coconut_where_rest_0),] if _coconut_where_ds_0 else []  #46 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lexDigits)  #41 (line in Coconut source)


if TYPE_CHECKING:  #50 (line in Coconut source)
    def _lex_exp(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #50 (line in Coconut source)

        if s[:1] in ("e", "E"):  #52 (line in Coconut source)
            signed = [(s[:2] + ds, u) for ds, u in lexDigits(s[2:])] if s[1:2] in ("+", "-") else []  #53 (line in Coconut source)
            unsigned = [(s[0] + ds, u) for ds, u in lexDigits(s[1:])]  #54 (line in Coconut source)
            return (signed + unsigned) or [("", s),]  #55 (line in Coconut source)
        return [("", s),]  #56 (line in Coconut source)


else:  #50 (line in Coconut source)
    @_coconut_match_params('0 s', {"s": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'})  #50 (line in Coconut source)
    def _lex_exp(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #50 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #50 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #50 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #50 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #50 (line in Coconut source)
        if not _coconut_match_check_0:  #52 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #52 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #52 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #52 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_0  #52 (line in Coconut source)
                if not _coconut_match_kwargs:  #52 (line in Coconut source)
                    _coconut_match_check_0 = True  #52 (line in Coconut source)
            if _coconut_match_check_0:  #52 (line in Coconut source)
                s = _coconut_match_set_name_s  #52 (line in Coconut source)
                if s[:1] in ("e", "E"):  #52 (line in Coconut source)

                    signed = [(s[:2] + ds, u) for ds, u in lexDigits(s[2:])] if s[1:2] in ("+", "-") else []  #53 (line in Coconut source)
                    unsigned = [(s[0] + ds, u) for ds, u in lexDigits(s[1:])]  #54 (line in Coconut source)
                    return (signed + unsigned) or [("", s),]  #55 (line in Coconut source)
                else:  #52 (line in Coconut source)
                    _coconut_match_check_0 = False  #52 (line in Coconut source)

        if not _coconut_match_check_0:  #56 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #56 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #56 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #56 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_1  #56 (line in Coconut source)
                if not _coconut_match_kwargs:  #56 (line in Coconut source)
                    _coconut_match_check_0 = True  #56 (line in Coconut source)
            if _coconut_match_check_0:  #56 (line in Coconut source)
                s = _coconut_match_set_name_s  #56 (line in Coconut source)

                return [("", s),]  #56 (line in Coconut source)



        if _coconut_match_check_0 is False:  #50 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _lex_exp:', _coconut_match_args, _coconut_match_kwargs)  #50 (line in Coconut source)




if TYPE_CHECKING:  #59 (line in Coconut source)
    @_coconut_tco  #59 (line in Coconut source)
    def _lex_frac_exp(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #59 (line in Coconut source)

        _coconut_case_item_0 = s  #61 (line in Coconut source)
        if _coconut.bool():  #61 (line in Coconut source)
            frac = _coconut_sentinel  #61 (line in Coconut source)
            if frac[:1].isdigit():  #61 (line in Coconut source)
                return [("." + ds + e, u) for ds, t in lexDigits(frac) for e, u in _lex_exp(t)]  #61 (line in Coconut source)
        return _lex_exp(s)  #62 (line in Coconut source)


else:  #59 (line in Coconut source)
    @_coconut_tco  #59 (line in Coconut source)
    @_coconut_match_params('0 s', {"s": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'})  #60 (line in Coconut source)
    def _lex_frac_exp(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #59 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #59 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #59 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #59 (line in Coconut source)
        if not _coconut_match_check_1:  #61 (line in Coconut source)
            if _coconut_match_args_len == 1:  #61 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith(".")):  #61 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0][1:]  #61 (line in Coconut source)
                    _coconut_match_set_name_frac = _coconut_match_temp_2  #61 (line in Coconut source)
                    if not _coconut_match_kwargs:  #61 (line in Coconut source)
                        _coconut_match_check_1 = True  #61 (line in Coconut source)
            if _coconut_match_check_1:  #61 (line in Coconut source)
                frac = _coconut_match_set_name_frac  #61 (line in Coconut source)
                if frac[:1].isdigit():  #61 (line in Coconut source)

                    return [("." + ds + e, u) for ds, t in lexDigits(frac) for e, u in _lex_exp(t)]  #61 (line in Coconut source)
                else:  #61 (line in Coconut source)
                    _coconut_match_check_1 = False  #61 (line in Coconut source)

        if not _coconut_match_check_1:  #62 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #62 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #62 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_3  #62 (line in Coconut source)
                if not _coconut_match_kwargs:  #62 (line in Coconut source)
                    _coconut_match_check_1 = True  #62 (line in Coconut source)
            if _coconut_match_check_1:  #62 (line in Coconut source)
                s = _coconut_match_set_name_s  #62 (line in Coconut source)

                return _coconut_tail_call_of(_lex_exp)(s)  #62 (line in Coconut source)



        if _coconut_match_check_1 is False:  #59 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _lex_frac_exp:', _coconut_match_args, _coconut_match_kwargs)  #59 (line in Coconut source)




_ascii_names: T.Tuple[str, ...] = (  #65 (line in Coconut source)
    "NUL", "SOH", "STX", "ETX", "EOT", "ENQ", "ACK", "BEL", "BS", "HT", "LF", "VT",  #66 (line in Coconut source)
    "FF", "CR", "SO", "SI", "DLE", "DC1", "DC2", "DC3", "DC4", "NAK", "SYN", "ETB",  #67 (line in Coconut source)
    "CAN", "EM", "SUB", "ESC", "FS", "GS", "RS", "US", "SP")  #68 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #65 (line in Coconut source)

#: the characters with ASCII control names (and SP and DEL)
_ascii_codes: T.Dict[str, str] = {**{name: chr(i) for i, name in enumerate(_ascii_names)}, "DEL": "\x7f"}  #72 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #72 (line in Coconut source)

#: longest first, so that SOH isn't read as SO followed by H
_ascii_by_length: T.List[str] = sorted(_ascii_codes, key=len, reverse=True)  #75 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #75 (line in Coconut source)

_simple_escapes: T.Dict[str, str] = {  #77 (line in Coconut source)
    "a": "\a",  #78 (line in Coconut source)
    "b": "\b",  #79 (line in Coconut source)
    "f": "\f",  #80 (line in Coconut source)
    "n": "\n",  #81 (line in Coconut source)
    "r": "\r",  #82 (line in Coconut source)
    "t": "\t",  #83 (line in Coconut source)
    "v": "\v",  #84 (line in Coconut source)
    "\\": "\\",  #85 (line in Coconut source)
    '"': '"',  #86 (line in Coconut source)
    "'": "'"}  #87 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #77 (line in Coconut source)


def _char_in_base(base: int, digits: str, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #91 (line in Coconut source)
    _coconut_where_ds_1, _coconut_where_rest_1 = _span(lambda c: c in digits, s)  #93 (line in Coconut source)


    return [(chr(int(_coconut_where_ds_1, base)), _coconut_where_rest_1),] if _coconut_where_ds_1 else []  #92 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_char_in_base)  #91 (line in Coconut source)


if TYPE_CHECKING:  #96 (line in Coconut source)
    @_coconut_tco  #96 (line in Coconut source)
    def readLitChar(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #96 (line in Coconut source)
        """
    import Data.Char
    readLitChar :: ReadS Char
    -- reads one (possibly escaped) character, as it would appear in a
    --  Haskell character or string literal
    """  #96 (line in Coconut source)

        if s == "":  #104 (line in Coconut source)
            return []  #104 (line in Coconut source)
        _coconut_case_item_1 = s  #105 (line in Coconut source)
        if _coconut.bool():  #105 (line in Coconut source)
            _coconut_case_esc_0 = _coconut_sentinel  #105 (line in Coconut source)
            if _coconut_case_esc_0[:1] in _simple_escapes and _coconut_case_esc_0[:1]:  #105 (line in Coconut source)
                return [(_simple_escapes[_coconut_case_esc_0[0]], _coconut_case_esc_0[1:]),]  #105 (line in Coconut source)
        _coconut_case_item_2 = s  #106 (line in Coconut source)
        if _coconut.bool():  #106 (line in Coconut source)
            _coconut_case_esc_1 = _coconut_sentinel  #106 (line in Coconut source)
            if _coconut_case_esc_1[:1] and "@" <= _coconut_case_esc_1[0] <= "_":  #106 (line in Coconut source)
                return [(chr(ord(_coconut_case_esc_1[0]) - 64), _coconut_case_esc_1[1:]),]  #106 (line in Coconut source)
        _coconut_case_item_3 = s  #107 (line in Coconut source)
        if _coconut.bool():  #107 (line in Coconut source)
            _coconut_case_esc_2 = _coconut_sentinel  #107 (line in Coconut source)
            if _coconut_case_esc_2[:1].isdigit():  #107 (line in Coconut source)
                return _char_in_base(10, "0123456789", _coconut_case_esc_2)  #107 (line in Coconut source)
        _coconut_case_item_4 = s  #108 (line in Coconut source)
        if _coconut.bool():  #108 (line in Coconut source)
            _coconut_case_esc_3 = _coconut_sentinel  #108 (line in Coconut source)
            return _char_in_base(16, "0123456789abcdefABCDEF", _coconut_case_esc_3)  #108 (line in Coconut source)
        _coconut_case_item_5 = s  #109 (line in Coconut source)
        if _coconut.bool():  #109 (line in Coconut source)
            _coconut_case_esc_4 = _coconut_sentinel  #109 (line in Coconut source)
            return _char_in_base(8, "01234567", _coconut_case_esc_4)  #109 (line in Coconut source)
        _coconut_case_item_6 = s  #110 (line in Coconut source)
        if _coconut.bool():  #110 (line in Coconut source)
            _coconut_case_esc_5 = _coconut_sentinel  #110 (line in Coconut source)
            return [(_ascii_codes[name], _coconut_case_esc_5[len(name):]) for name in _ascii_by_length if _coconut_case_esc_5.startswith(name)][  #110 (line in Coconut source)
                :1]  #111 (line in Coconut source)
        return [(s[0], s[1:]),]  #113 (line in Coconut source)


else:  #96 (line in Coconut source)
    @_coconut_tco  #96 (line in Coconut source)
    @_coconut_match_params('0 s', {"s": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'})  #102 (line in Coconut source)
    def readLitChar(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #96 (line in Coconut source)
        """
    import Data.Char
    readLitChar :: ReadS Char
    -- reads one (possibly escaped) character, as it would appear in a
    --  Haskell character or string literal
    """  #96 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #96 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #96 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #96 (line in Coconut source)
        if not _coconut_match_check_2:  #104 (line in Coconut source)
            if _coconut_match_args_len == 1:  #104 (line in Coconut source)
                if _coconut_match_args[0] == "":  #104 (line in Coconut source)
                    if not _coconut_match_kwargs:  #104 (line in Coconut source)
                        _coconut_match_check_2 = True  #104 (line in Coconut source)
            if _coconut_match_check_2:  #104 (line in Coconut source)

                return []  #104 (line in Coconut source)

        if not _coconut_match_check_2:  #105 (line in Coconut source)
            if _coconut_match_args_len == 1:  #105 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("\\")):  #105 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0][1:]  #105 (line in Coconut source)
                    _coconut_match_set_name_esc = _coconut_match_temp_4  #105 (line in Coconut source)
                    if not _coconut_match_kwargs:  #105 (line in Coconut source)
                        _coconut_match_check_2 = True  #105 (line in Coconut source)
            if _coconut_match_check_2:  #105 (line in Coconut source)
                esc = _coconut_match_set_name_esc  #105 (line in Coconut source)
                if esc[:1] in _simple_escapes and esc[:1]:  #105 (line in Coconut source)

                    return [(_simple_escapes[esc[0]], esc[1:]),]  #105 (line in Coconut source)
                else:  #105 (line in Coconut source)
                    _coconut_match_check_2 = False  #105 (line in Coconut source)

        if not _coconut_match_check_2:  #106 (line in Coconut source)
            if _coconut_match_args_len == 1:  #106 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 2) and (_coconut_match_args[0].startswith("\\^")):  #106 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0][2:]  #106 (line in Coconut source)
                    _coconut_match_set_name_esc = _coconut_match_temp_5  #106 (line in Coconut source)
                    if not _coconut_match_kwargs:  #106 (line in Coconut source)
                        _coconut_match_check_2 = True  #106 (line in Coconut source)
            if _coconut_match_check_2:  #106 (line in Coconut source)
                esc = _coconut_match_set_name_esc  #106 (line in Coconut source)
                if esc[:1] and "@" <= esc[0] <= "_":  #106 (line in Coconut source)

                    return [(chr(ord(esc[0]) - 64), esc[1:]),]  #106 (line in Coconut source)
                else:  #106 (line in Coconut source)
                    _coconut_match_check_2 = False  #106 (line in Coconut source)

        if not _coconut_match_check_2:  #107 (line in Coconut source)
            if _coconut_match_args_len == 1:  #107 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("\\")):  #107 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0][1:]  #107 (line in Coconut source)
                    _coconut_match_set_name_esc = _coconut_match_temp_6  #107 (line in Coconut source)
                    if not _coconut_match_kwargs:  #107 (line in Coconut source)
                        _coconut_match_check_2 = True  #107 (line in Coconut source)
            if _coconut_match_check_2:  #107 (line in Coconut source)
                esc = _coconut_match_set_name_esc  #107 (line in Coconut source)
                if esc[:1].isdigit():  #107 (line in Coconut source)

                    return _coconut_tail_call_of(_char_in_base)(10, "0123456789", esc)  #107 (line in Coconut source)
                else:  #107 (line in Coconut source)
                    _coconut_match_check_2 = False  #107 (line in Coconut source)

        if not _coconut_match_check_2:  #108 (line in Coconut source)
            if _coconut_match_args_len == 1:  #108 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 2) and (_coconut_match_args[0].startswith("\\x")):  #108 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0][2:]  #108 (line in Coconut source)
                    _coconut_match_set_name_esc = _coconut_match_temp_7  #108 (line in Coconut source)
                    if not _coconut_match_kwargs:  #108 (line in Coconut source)
                        _coconut_match_check_2 = True  #108 (line in Coconut source)
            if _coconut_match_check_2:  #108 (line in Coconut source)
                esc = _coconut_match_set_name_esc  #108 (line in Coconut source)

                return _coconut_tail_call_of(_char_in_base)(16, "0123456789abcdefABCDEF", esc)  #108 (line in Coconut source)

        if not _coconut_match_check_2:  #109 (line in Coconut source)
            if _coconut_match_args_len == 1:  #109 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 2) and (_coconut_match_args[0].startswith("\\o")):  #109 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0][2:]  #109 (line in Coconut source)
                    _coconut_match_set_name_esc = _coconut_match_temp_8  #109 (line in Coconut source)
                    if not _coconut_match_kwargs:  #109 (line in Coconut source)
                        _coconut_match_check_2 = True  #109 (line in Coconut source)
            if _coconut_match_check_2:  #109 (line in Coconut source)
                esc = _coconut_match_set_name_esc  #109 (line in Coconut source)

                return _coconut_tail_call_of(_char_in_base)(8, "01234567", esc)  #109 (line in Coconut source)

        if not _coconut_match_check_2:  #110 (line in Coconut source)
            if _coconut_match_args_len == 1:  #110 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("\\")):  #110 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0][1:]  #110 (line in Coconut source)
                    _coconut_match_set_name_esc = _coconut_match_temp_9  #110 (line in Coconut source)
                    if not _coconut_match_kwargs:  #110 (line in Coconut source)
                        _coconut_match_check_2 = True  #110 (line in Coconut source)
            if _coconut_match_check_2:  #110 (line in Coconut source)
                esc = _coconut_match_set_name_esc  #110 (line in Coconut source)

                return [(_ascii_codes[name], esc[len(name):]) for name in _ascii_by_length if esc.startswith(name)][  #110 (line in Coconut source)
                    :1]  #111 (line in Coconut source)

        if not _coconut_match_check_2:  #113 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #113 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #113 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_10  #113 (line in Coconut source)
                if not _coconut_match_kwargs:  #113 (line in Coconut source)
                    _coconut_match_check_2 = True  #113 (line in Coconut source)
            if _coconut_match_check_2:  #113 (line in Coconut source)
                s = _coconut_match_set_name_s  #113 (line in Coconut source)

                return [(s[0], s[1:]),]  #113 (line in Coconut source)



        if _coconut_match_check_2 is False:  #96 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def readLitChar:', _coconut_match_args, _coconut_match_kwargs)  #96 (line in Coconut source)




def lexLitChar(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #116 (line in Coconut source)
    """
    import Data.Char
    lexLitChar :: ReadS String
    -- like readLitChar, but returns the unprocessed text of the character
    """  #121 (line in Coconut source)
    return [(s[:len(s) - len(rest)], rest) for _, rest in readLitChar(s)]  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lexLitChar)  #116 (line in Coconut source)


if TYPE_CHECKING:  #125 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    def _read_string_body(acc: T.Tuple[str, ...], rest: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #125 (line in Coconut source)
        """Read the rest of a string literal after its opening quote, after the characters in acc."""  #125 (line in Coconut source)

        if rest == "":  #128 (line in Coconut source)
            return []  #128 (line in Coconut source)
        _coconut_case_item_7 = rest  #129 (line in Coconut source)
        if _coconut.bool():  #129 (line in Coconut source)
            _coconut_case_rest_0 = _coconut_sentinel  #129 (line in Coconut source)
            return [("".join(acc), _coconut_case_rest_0),]  #129 (line in Coconut source)
        _coconut_case_item_8 = rest  #130 (line in Coconut source)
        if _coconut.bool():  #130 (line in Coconut source)
            _coconut_case_rest_1 = _coconut_sentinel  #130 (line in Coconut source)
            return _read_string_body(acc, _coconut_case_rest_1)  #130 (line in Coconut source)
# a string gap: backslash, whitespace, backslash
        _coconut_case_item_9 = rest  #132 (line in Coconut source)
        if _coconut.bool():  #132 (line in Coconut source)
            gap = _coconut_sentinel  #132 (line in Coconut source)
            if gap[:1].isspace():  #132 (line in Coconut source)
                gap_end = gap.find("\\")  #133 (line in Coconut source)
                return _read_string_body(acc, gap[gap_end + 1:]) if gap_end >= 0 else []  #134 (line in Coconut source)
        if readLitChar(rest):  #135 (line in Coconut source)
            [(c, after)] = readLitChar(rest)  #136 (line in Coconut source)
            return _read_string_body(acc + (c,), after)  #137 (line in Coconut source)
        return []  #138 (line in Coconut source)


#: the digits of each base that a number literal can be written in
else:  #125 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    @_coconut_match_params('0 acc, rest', {"acc": 'T.Tuple[str, ...]', "rest": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'})  #126 (line in Coconut source)
    def _read_string_body(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #125 (line in Coconut source)
        """Read the rest of a string literal after its opening quote, after the characters in acc."""  #125 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #125 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #125 (line in Coconut source)
        while True:  #125 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #125 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #125 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #125 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #125 (line in Coconut source)
            if not _coconut_match_check_3:  #128 (line in Coconut source)
                if _coconut_match_args_len == 2:  #128 (line in Coconut source)
                    if _coconut_match_args[1] == "":  #128 (line in Coconut source)
                        if not _coconut_match_kwargs:  #128 (line in Coconut source)
                            _coconut_match_check_3 = True  #128 (line in Coconut source)
                if _coconut_match_check_3:  #128 (line in Coconut source)

                    return []  #128 (line in Coconut source)

            if not _coconut_match_check_3:  #129 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs):  #129 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith('"')):  #129 (line in Coconut source)
                        _coconut_match_set_name_acc = _coconut_match_args[0]  #129 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_args[1][1:]  #129 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_11  #129 (line in Coconut source)
                        if not _coconut_match_kwargs:  #129 (line in Coconut source)
                            _coconut_match_check_3 = True  #129 (line in Coconut source)
                if _coconut_match_check_3:  #129 (line in Coconut source)
                    acc = _coconut_match_set_name_acc  #129 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #129 (line in Coconut source)

                    return [("".join(acc), rest),]  #129 (line in Coconut source)

            if not _coconut_match_check_3:  #130 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs):  #130 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 2) and (_coconut_match_args[1].startswith("\\&")):  #130 (line in Coconut source)
                        _coconut_match_set_name_acc = _coconut_match_args[0]  #130 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_args[1][2:]  #130 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_12  #130 (line in Coconut source)
                        if not _coconut_match_kwargs:  #130 (line in Coconut source)
                            _coconut_match_check_3 = True  #130 (line in Coconut source)
                if _coconut_match_check_3:  #130 (line in Coconut source)
                    acc = _coconut_match_set_name_acc  #130 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #130 (line in Coconut source)

                    try:  #130 (line in Coconut source)
                        _coconut_tre_check_0 = _read_string_body is _coconut_recursive_func_0  #130 (line in Coconut source)
                    except _coconut.NameError:  #130 (line in Coconut source)
                        _coconut_tre_check_0 = False  #130 (line in Coconut source)
                    if _coconut_tre_check_0:  #130 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(acc, rest)  #130 (line in Coconut source)
                        continue  #130 (line in Coconut source)
                    else:  #130 (line in Coconut source)
                        return _coconut_tail_call_of(_read_string_body)(acc, rest)  #130 (line in Coconut source)



            if not _coconut_match_check_3:  #132 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs):  #132 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith("\\")):  #132 (line in Coconut source)
                        _coconut_match_set_name_acc = _coconut_match_args[0]  #132 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_args[1][1:]  #132 (line in Coconut source)
                        _coconut_match_set_name_gap = _coconut_match_temp_13  #132 (line in Coconut source)
                        if not _coconut_match_kwargs:  #132 (line in Coconut source)
                            _coconut_match_check_3 = True  #132 (line in Coconut source)
                if _coconut_match_check_3:  #132 (line in Coconut source)
                    acc = _coconut_match_set_name_acc  #132 (line in Coconut source)
                    gap = _coconut_match_set_name_gap  #132 (line in Coconut source)
                    if gap[:1].isspace():  #132 (line in Coconut source)

                        gap_end = gap.find("\\")  #133 (line in Coconut source)
                        if gap_end >= 0:  #134 (line in Coconut source)
                            try:  #134 (line in Coconut source)
                                _coconut_tre_check_0 = _read_string_body is _coconut_recursive_func_0  #134 (line in Coconut source)
                            except _coconut.NameError:  #134 (line in Coconut source)
                                _coconut_tre_check_0 = False  #134 (line in Coconut source)
                            if _coconut_tre_check_0:  #134 (line in Coconut source)
                                (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(acc, gap[gap_end + 1:])  #134 (line in Coconut source)
                                continue  #134 (line in Coconut source)
                            else:  #134 (line in Coconut source)
                                return _coconut_tail_call_of(_read_string_body)(acc, gap[gap_end + 1:])  #134 (line in Coconut source)
                        return []  #134 (line in Coconut source)
                    else:  #132 (line in Coconut source)
                        _coconut_match_check_3 = False  #132 (line in Coconut source)

            if not _coconut_match_check_3:  #135 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #135 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("rest" in _coconut_match_kwargs)):  #135 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("acc")  #135 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rest")  #135 (line in Coconut source)
                    _coconut_match_set_name_acc = _coconut_match_temp_14  #135 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_15  #135 (line in Coconut source)
                    if not _coconut_match_kwargs:  #135 (line in Coconut source)
                        _coconut_match_check_3 = True  #135 (line in Coconut source)
                if _coconut_match_check_3:  #135 (line in Coconut source)
                    acc = _coconut_match_set_name_acc  #135 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #135 (line in Coconut source)
                    if readLitChar(rest):  #135 (line in Coconut source)

                        [(c, after)] = readLitChar(rest)  #136 (line in Coconut source)
                        try:  #137 (line in Coconut source)
                            _coconut_tre_check_0 = _read_string_body is _coconut_recursive_func_0  #137 (line in Coconut source)
                        except _coconut.NameError:  #137 (line in Coconut source)
                            _coconut_tre_check_0 = False  #137 (line in Coconut source)
                        if _coconut_tre_check_0:  #137 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(acc + (c,), after)  #137 (line in Coconut source)
                            continue  #137 (line in Coconut source)
                        else:  #137 (line in Coconut source)
                            return _coconut_tail_call_of(_read_string_body)(acc + (c,), after)  #137 (line in Coconut source)

                    else:  #135 (line in Coconut source)
                        _coconut_match_check_3 = False  #135 (line in Coconut source)

            if not _coconut_match_check_3:  #138 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #138 (line in Coconut source)
                if _coconut_match_args_len == 2:  #138 (line in Coconut source)
                    if not _coconut_match_kwargs:  #138 (line in Coconut source)
                        _coconut_match_check_3 = True  #138 (line in Coconut source)
                if _coconut_match_check_3:  #138 (line in Coconut source)

                    return []  #138 (line in Coconut source)




            if _coconut_match_check_3 is False:  #125 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _read_string_body:', _coconut_match_args, _coconut_match_kwargs)  #125 (line in Coconut source)
            return None  #125 (line in Coconut source)

    _coconut_recursive_func_0 = _read_string_body  #125 (line in Coconut source)



_base_digits: T.Dict[str, str] = {"x": "0123456789abcdefABCDEF", "o": "01234567", "b": "01"}  #142 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #142 (line in Coconut source)


if TYPE_CHECKING:  #145 (line in Coconut source)
    @_coconut_tco  #145 (line in Coconut source)
    def lex(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #145 (line in Coconut source)
        """
    lex :: ReadS String
    -- lex reads a single Haskell token from the beginning of a string,
    --  skipping leading whitespace, as in the Haskell Report
    """  #145 (line in Coconut source)

        if s[:1].isspace():  #152 (line in Coconut source)
            return lex(s.lstrip())  #152 (line in Coconut source)
        if s == "":  #153 (line in Coconut source)
            return [("", ""),]  #153 (line in Coconut source)
        _coconut_case_item_10 = s  #154 (line in Coconut source)
        if _coconut.bool():  #155 (line in Coconut source)
            _coconut_case_rest_2 = _coconut_sentinel  #154 (line in Coconut source)
            return [("'" + ch + "'", t[1:])  #155 (line in Coconut source)
                for ch, t in lexLitChar(_coconut_case_rest_2)  #156 (line in Coconut source)
                if ch != "'" and t[:1] == "'"]  #157 (line in Coconut source)
        _coconut_case_item_11 = s  #159 (line in Coconut source)
        if _coconut.bool():  #159 (line in Coconut source)
            _coconut_case_rest_3 = _coconut_sentinel  #159 (line in Coconut source)
            return [('"' + _coconut_case_rest_3[:len(_coconut_case_rest_3) - len(t)], t) for _, t in _read_string_body((), _coconut_case_rest_3)]  #159 (line in Coconut source)
        if s[0] in _single_chars:  #160 (line in Coconut source)
            return [(s[0], s[1:]),]  #160 (line in Coconut source)
        if s[0] in _symbol_chars:  #161 (line in Coconut source)
            return [_span(lambda x: x in _symbol_chars, s),]  #161 (line in Coconut source)
        if s[0].isalpha():  #162 (line in Coconut source)
            return [_span(_is_id_char, s),]  #162 (line in Coconut source)
        _coconut_case_item_12 = s  #163 (line in Coconut source)
        if _coconut.bool():  #164 (line in Coconut source)
            based = _coconut_sentinel  #163 (line in Coconut source)
            if based[:1].lower() in _base_digits and based[1:2] and based[1] in _base_digits[based[0].lower()]:  #164 (line in Coconut source)
                _coconut_where_ds_2, _coconut_where_rest_2 = _span(lambda x: x in _base_digits[based[0].lower()], based[1:])  #167 (line in Coconut source)
                return [("0" + based[0] + _coconut_where_ds_2, _coconut_where_rest_2),]  #166 (line in Coconut source)

        if s[0].isdigit():  #168 (line in Coconut source)
            _coconut_where_ds_3, _coconut_where_t_0 = _span(((lambda _coconut_obj: _coconut_obj.isdigit()) if TYPE_CHECKING else _coconut.operator.methodcaller("isdigit")), s)  #170 (line in Coconut source)
            return [(_coconut_where_ds_3 + fe, u) for fe, u in _lex_frac_exp(_coconut_where_t_0)]  #169 (line in Coconut source)

        return []  #171 (line in Coconut source)


# Parsing:


else:  #145 (line in Coconut source)
    @_coconut_tco  #145 (line in Coconut source)
    @_coconut_match_params('0 s', {"s": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'})  #150 (line in Coconut source)
    def lex(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #145 (line in Coconut source)
        """
    lex :: ReadS String
    -- lex reads a single Haskell token from the beginning of a string,
    --  skipping leading whitespace, as in the Haskell Report
    """  #145 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #145 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #145 (line in Coconut source)
        while True:  #145 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #145 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #145 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #145 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #145 (line in Coconut source)
            if not _coconut_match_check_4:  #152 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #152 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #152 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #152 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_16  #152 (line in Coconut source)
                    if not _coconut_match_kwargs:  #152 (line in Coconut source)
                        _coconut_match_check_4 = True  #152 (line in Coconut source)
                if _coconut_match_check_4:  #152 (line in Coconut source)
                    s = _coconut_match_set_name_s  #152 (line in Coconut source)
                    if s[:1].isspace():  #152 (line in Coconut source)

                        try:  #152 (line in Coconut source)
                            _coconut_tre_check_0 = lex is _coconut_recursive_func_1  #152 (line in Coconut source)
                        except _coconut.NameError:  #152 (line in Coconut source)
                            _coconut_tre_check_0 = False  #152 (line in Coconut source)
                        if _coconut_tre_check_0:  #152 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(s.lstrip())  #152 (line in Coconut source)
                            continue  #152 (line in Coconut source)
                        else:  #152 (line in Coconut source)
                            return _coconut_tail_call_of(lex)(s.lstrip())  #152 (line in Coconut source)

                    else:  #152 (line in Coconut source)
                        _coconut_match_check_4 = False  #152 (line in Coconut source)

            if not _coconut_match_check_4:  #153 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #153 (line in Coconut source)
                if _coconut_match_args_len == 1:  #153 (line in Coconut source)
                    if _coconut_match_args[0] == "":  #153 (line in Coconut source)
                        if not _coconut_match_kwargs:  #153 (line in Coconut source)
                            _coconut_match_check_4 = True  #153 (line in Coconut source)
                if _coconut_match_check_4:  #153 (line in Coconut source)

                    return [("", ""),]  #153 (line in Coconut source)

            if not _coconut_match_check_4:  #154 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #154 (line in Coconut source)
                if _coconut_match_args_len == 1:  #154 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("'")):  #154 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_args[0][1:]  #154 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_17  #154 (line in Coconut source)
                        if not _coconut_match_kwargs:  #154 (line in Coconut source)
                            _coconut_match_check_4 = True  #154 (line in Coconut source)
                if _coconut_match_check_4:  #154 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #154 (line in Coconut source)

                    return [("'" + ch + "'", t[1:])  #155 (line in Coconut source)
                        for ch, t in lexLitChar(rest)  #156 (line in Coconut source)
                        if ch != "'" and t[:1] == "'"]  #157 (line in Coconut source)

            if not _coconut_match_check_4:  #159 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #159 (line in Coconut source)
                if _coconut_match_args_len == 1:  #159 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith('"')):  #159 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_args[0][1:]  #159 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_18  #159 (line in Coconut source)
                        if not _coconut_match_kwargs:  #159 (line in Coconut source)
                            _coconut_match_check_4 = True  #159 (line in Coconut source)
                if _coconut_match_check_4:  #159 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #159 (line in Coconut source)

                    return [('"' + rest[:len(rest) - len(t)], t) for _, t in _read_string_body((), rest)]  #159 (line in Coconut source)

            if not _coconut_match_check_4:  #160 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #160 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #160 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_19  #160 (line in Coconut source)
                    if not _coconut_match_kwargs:  #160 (line in Coconut source)
                        _coconut_match_check_4 = True  #160 (line in Coconut source)
                if _coconut_match_check_4:  #160 (line in Coconut source)
                    s = _coconut_match_set_name_s  #160 (line in Coconut source)
                    if s[0] in _single_chars:  #160 (line in Coconut source)

                        return [(s[0], s[1:]),]  #160 (line in Coconut source)
                    else:  #160 (line in Coconut source)
                        _coconut_match_check_4 = False  #160 (line in Coconut source)

            if not _coconut_match_check_4:  #161 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #161 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #161 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #161 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_20  #161 (line in Coconut source)
                    if not _coconut_match_kwargs:  #161 (line in Coconut source)
                        _coconut_match_check_4 = True  #161 (line in Coconut source)
                if _coconut_match_check_4:  #161 (line in Coconut source)
                    s = _coconut_match_set_name_s  #161 (line in Coconut source)
                    if s[0] in _symbol_chars:  #161 (line in Coconut source)

                        return [_span(lambda x: x in _symbol_chars, s),]  #161 (line in Coconut source)
                    else:  #161 (line in Coconut source)
                        _coconut_match_check_4 = False  #161 (line in Coconut source)

            if not _coconut_match_check_4:  #162 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #162 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #162 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #162 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_21  #162 (line in Coconut source)
                    if not _coconut_match_kwargs:  #162 (line in Coconut source)
                        _coconut_match_check_4 = True  #162 (line in Coconut source)
                if _coconut_match_check_4:  #162 (line in Coconut source)
                    s = _coconut_match_set_name_s  #162 (line in Coconut source)
                    if s[0].isalpha():  #162 (line in Coconut source)

                        return [_span(_is_id_char, s),]  #162 (line in Coconut source)
                    else:  #162 (line in Coconut source)
                        _coconut_match_check_4 = False  #162 (line in Coconut source)

            if not _coconut_match_check_4:  #163 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #163 (line in Coconut source)
                if _coconut_match_args_len == 1:  #163 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("0")):  #163 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_args[0][1:]  #163 (line in Coconut source)
                        _coconut_match_set_name_based = _coconut_match_temp_22  #163 (line in Coconut source)
                        if not _coconut_match_kwargs:  #163 (line in Coconut source)
                            _coconut_match_check_4 = True  #163 (line in Coconut source)
                if _coconut_match_check_4:  #163 (line in Coconut source)
                    based = _coconut_match_set_name_based  #163 (line in Coconut source)
                    if based[:1].lower() in _base_digits and based[1:2] and based[1] in _base_digits[based[0].lower()]:  #164 (line in Coconut source)

                        _coconut_where_ds_2, _coconut_where_rest_2 = _span(lambda x: x in _base_digits[based[0].lower()], based[1:])  #167 (line in Coconut source)
                        return [("0" + based[0] + _coconut_where_ds_2, _coconut_where_rest_2),]  #166 (line in Coconut source)

                    else:  #164 (line in Coconut source)
                        _coconut_match_check_4 = False  #163 (line in Coconut source)

            if not _coconut_match_check_4:  #168 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #168 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #168 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #168 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_23  #168 (line in Coconut source)
                    if not _coconut_match_kwargs:  #168 (line in Coconut source)
                        _coconut_match_check_4 = True  #168 (line in Coconut source)
                if _coconut_match_check_4:  #168 (line in Coconut source)
                    s = _coconut_match_set_name_s  #168 (line in Coconut source)
                    if s[0].isdigit():  #168 (line in Coconut source)

                        _coconut_where_ds_3, _coconut_where_t_0 = _span(((lambda _coconut_obj: _coconut_obj.isdigit()) if TYPE_CHECKING else _coconut.operator.methodcaller("isdigit")), s)  #170 (line in Coconut source)
                        return [(_coconut_where_ds_3 + fe, u) for fe, u in _lex_frac_exp(_coconut_where_t_0)]  #169 (line in Coconut source)

                    else:  #168 (line in Coconut source)
                        _coconut_match_check_4 = False  #168 (line in Coconut source)

            if not _coconut_match_check_4:  #171 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #171 (line in Coconut source)
                if _coconut_match_args_len == 1:  #171 (line in Coconut source)
                    if not _coconut_match_kwargs:  #171 (line in Coconut source)
                        _coconut_match_check_4 = True  #171 (line in Coconut source)
                if _coconut_match_check_4:  #171 (line in Coconut source)

                    return []  #171 (line in Coconut source)






            if _coconut_match_check_4 is False:  #145 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def lex:', _coconut_match_args, _coconut_match_kwargs)  #145 (line in Coconut source)
            return None  #145 (line in Coconut source)

    _coconut_recursive_func_1 = lex  #145 (line in Coconut source)



def _expect(token: str, s: str) -> _coconut.typing.Optional[str]:  #177 (line in Coconut source)
    """The rest of s after token, if token comes next."""  #178 (line in Coconut source)
    _coconut_match_to_0 = lex(s)  #179 (line in Coconut source)
    _coconut_match_check_5 = False  #179 (line in Coconut source)
    if TYPE_CHECKING:  #179 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #179 (line in Coconut source)
        rest = _coconut_sentinel  #179 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_to_0) == 1):  #179 (line in Coconut source)
        _coconut_match_temp_24 = _coconut_match_to_0[0]  #179 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_24) == 2) and (_coconut_match_temp_24[0] == token):  #179 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_24[1]  #179 (line in Coconut source)
            _coconut_match_check_5 = True  #179 (line in Coconut source)
    if _coconut_match_check_5:  #179 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #179 (line in Coconut source)
    if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)):  #179 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'match [(==token, rest)] in lex(s):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #179 (line in Coconut source)
    if _coconut_match_check_5:  #179 (line in Coconut source)
        return rest  #180 (line in Coconut source)
    return None  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expect)  #177 (line in Coconut source)


def _after(tokens: _coconut.typing.Iterable[str], s: str) -> _coconut.typing.Sequence[str]:  #184 (line in Coconut source)
    """The rest of s after tokens, if they come next (as a list of zero or one strs)."""  #185 (line in Coconut source)
    return reduce(lambda rests, token: [u for t in rests for u in (_expect(token, t),) if u is not None], tokens, [s,])  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after)  #184 (line in Coconut source)


if TYPE_CHECKING:  #189 (line in Coconut source)
    def _read_number_token(token: str) -> T.Any:  #189 (line in Coconut source)

        if token[:2].lower() in ("0x", "0o", "0b"):  #191 (line in Coconut source)
            return int(token, 0)  #191 (line in Coconut source)
        if any((c in token for c in ".eE")):  #192 (line in Coconut source)
            return float(token)  #192 (line in Coconut source)
        return int(token)  #193 (line in Coconut source)


# A "fromList [...]" is read before its type is known, which can be one that
# keeps the order of the list, or its duplicates.


else:  #189 (line in Coconut source)
    @_coconut_match_params('0 token', {"token": 'str', "return": 'T.Any'})  #189 (line in Coconut source)
    def _read_number_token(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #189 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #189 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #189 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #189 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #189 (line in Coconut source)
        if not _coconut_match_check_6:  #191 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #191 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("token" in _coconut_match_kwargs)):  #191 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("token")  #191 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_25  #191 (line in Coconut source)
                if not _coconut_match_kwargs:  #191 (line in Coconut source)
                    _coconut_match_check_6 = True  #191 (line in Coconut source)
            if _coconut_match_check_6:  #191 (line in Coconut source)
                token = _coconut_match_set_name_token  #191 (line in Coconut source)
                if token[:2].lower() in ("0x", "0o", "0b"):  #191 (line in Coconut source)

                    return int(token, 0)  #191 (line in Coconut source)
                else:  #191 (line in Coconut source)
                    _coconut_match_check_6 = False  #191 (line in Coconut source)

        if not _coconut_match_check_6:  #192 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #192 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("token" in _coconut_match_kwargs)):  #192 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("token")  #192 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_26  #192 (line in Coconut source)
                if not _coconut_match_kwargs:  #192 (line in Coconut source)
                    _coconut_match_check_6 = True  #192 (line in Coconut source)
            if _coconut_match_check_6:  #192 (line in Coconut source)
                token = _coconut_match_set_name_token  #192 (line in Coconut source)
                if any((c in token for c in ".eE")):  #192 (line in Coconut source)

                    return float(token)  #192 (line in Coconut source)
                else:  #192 (line in Coconut source)
                    _coconut_match_check_6 = False  #192 (line in Coconut source)

        if not _coconut_match_check_6:  #193 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #193 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("token" in _coconut_match_kwargs)):  #193 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("token")  #193 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_27  #193 (line in Coconut source)
                if not _coconut_match_kwargs:  #193 (line in Coconut source)
                    _coconut_match_check_6 = True  #193 (line in Coconut source)
            if _coconut_match_check_6:  #193 (line in Coconut source)
                token = _coconut_match_set_name_token  #193 (line in Coconut source)

                return int(token)  #193 (line in Coconut source)







        if _coconut_match_check_6 is False:  #189 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_number_token:', _coconut_match_args, _coconut_match_kwargs)  #189 (line in Coconut source)




class _ListedDict(dict):  #200 (line in Coconut source)
    listed: T.List[T.Any]  #201 (line in Coconut source)


    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #201 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #201 (line in Coconut source)

class _ListedSet(set):  #204 (line in Coconut source)
    listed: T.List[T.Any]  #205 (line in Coconut source)


    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #205 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #205 (line in Coconut source)

def _from_list(items: T.List[T.Any]) -> T.Any:  #208 (line in Coconut source)
    """The dict or set of what's in a list, which keeps the list."""  #209 (line in Coconut source)
    pairs = all(((isinstance)(x, tuple) and len(x) == 2 for x in items))  #210 (line in Coconut source)
    found = _ListedDict(items) if pairs else _ListedSet((tuple(x) if (isinstance)(x, list) else x for x in items))  #211 (line in Coconut source)
    found.listed = items  # NOQA (setting the field of a new object)  #212 (line in Coconut source)
    return found  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_list)  #208 (line in Coconut source)


if TYPE_CHECKING:  #216 (line in Coconut source)
    @_coconut_tco  #216 (line in Coconut source)
    def _plain(x: T.Any) -> T.Any:  #216 (line in Coconut source)
        """What was read, with ordinary dicts and sets."""  #216 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(_ListedDict, _coconut.typing.cast(_ListedDict, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #219 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #219 (line in Coconut source)
            _coconut_case_x_0 = x  #219 (line in Coconut source)
            return {_plain(k): _plain(v) for k, v in _coconut_case_x_0.items()}  #219 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(_ListedSet, _coconut.typing.cast(_ListedSet, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #220 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #220 (line in Coconut source)
            _coconut_case_x_1 = x  #220 (line in Coconut source)
            return set(map(_plain, _coconut_case_x_1))  #220 (line in Coconut source)
        if _coconut.isinstance(x, list):  #221 (line in Coconut source)
            _coconut_case_x_2 = x  #221 (line in Coconut source)
            return [_plain(y) for y in _coconut_case_x_2]  #221 (line in Coconut source)
        _coconut_case_x_3 = x  #222 (line in Coconut source)
        if type(_coconut_case_x_3) is tuple:  #222 (line in Coconut source)
            return tuple(map(_plain, _coconut_case_x_3))  #222 (line in Coconut source)
        _coconut_case_item_13 = x  #223 (line in Coconut source)
        if _coconut.bool():  #223 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #223 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, tuple)  #223 (line in Coconut source)
            if (hasattr)(_coconut_case_x_4, "_fields"):  #223 (line in Coconut source)
                return type(_coconut_case_x_4)(*map(_plain, tuple.__iter__(_coconut_case_x_4)))  #223 (line in Coconut source)
        _coconut_case_x_5 = _coconut_sentinel  #224 (line in Coconut source)
        return _coconut_case_x_5  #224 (line in Coconut source)


else:  #216 (line in Coconut source)
    @_coconut_tco  #216 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.Any'})  #217 (line in Coconut source)
    def _plain(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #216 (line in Coconut source)
        """What was read, with ordinary dicts and sets."""  #216 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #216 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #216 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #216 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #216 (line in Coconut source)
        if not _coconut_match_check_7:  #219 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #219 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #219 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #219 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_28, _ListedDict):  #219 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_28  #219 (line in Coconut source)
                    if not _coconut_match_kwargs:  #219 (line in Coconut source)
                        _coconut_match_check_7 = True  #219 (line in Coconut source)
            if _coconut_match_check_7:  #219 (line in Coconut source)
                x = _coconut_match_set_name_x  #219 (line in Coconut source)

                return {_plain(k): _plain(v) for k, v in x.items()}  #219 (line in Coconut source)

        if not _coconut_match_check_7:  #220 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #220 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #220 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #220 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_29, _ListedSet):  #220 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_29  #220 (line in Coconut source)
                    if not _coconut_match_kwargs:  #220 (line in Coconut source)
                        _coconut_match_check_7 = True  #220 (line in Coconut source)
            if _coconut_match_check_7:  #220 (line in Coconut source)
                x = _coconut_match_set_name_x  #220 (line in Coconut source)

                return set(map(_plain, x))  #220 (line in Coconut source)

        if not _coconut_match_check_7:  #221 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #221 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #221 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #221 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_30, list):  #221 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_30  #221 (line in Coconut source)
                    if not _coconut_match_kwargs:  #221 (line in Coconut source)
                        _coconut_match_check_7 = True  #221 (line in Coconut source)
            if _coconut_match_check_7:  #221 (line in Coconut source)
                x = _coconut_match_set_name_x  #221 (line in Coconut source)

                return [_plain(y) for y in x]  #221 (line in Coconut source)

        if not _coconut_match_check_7:  #222 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #222 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #222 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #222 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_31  #222 (line in Coconut source)
                if not _coconut_match_kwargs:  #222 (line in Coconut source)
                    _coconut_match_check_7 = True  #222 (line in Coconut source)
            if _coconut_match_check_7:  #222 (line in Coconut source)
                x = _coconut_match_set_name_x  #222 (line in Coconut source)
                if type(x) is tuple:  #222 (line in Coconut source)

                    return tuple(map(_plain, x))  #222 (line in Coconut source)
                else:  #222 (line in Coconut source)
                    _coconut_match_check_7 = False  #222 (line in Coconut source)

        if not _coconut_match_check_7:  #223 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #223 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #223 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #223 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_32, tuple):  #223 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_32  #223 (line in Coconut source)
                    if not _coconut_match_kwargs:  #223 (line in Coconut source)
                        _coconut_match_check_7 = True  #223 (line in Coconut source)
            if _coconut_match_check_7:  #223 (line in Coconut source)
                x = _coconut_match_set_name_x  #223 (line in Coconut source)
                if (hasattr)(x, "_fields"):  #223 (line in Coconut source)

                    return _coconut_tail_call_of(type(x))(*map(_plain, tuple.__iter__(x)))  #223 (line in Coconut source)
                else:  #223 (line in Coconut source)
                    _coconut_match_check_7 = False  #223 (line in Coconut source)

        if not _coconut_match_check_7:  #224 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #224 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #224 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #224 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_33  #224 (line in Coconut source)
                if not _coconut_match_kwargs:  #224 (line in Coconut source)
                    _coconut_match_check_7 = True  #224 (line in Coconut source)
            if _coconut_match_check_7:  #224 (line in Coconut source)
                x = _coconut_match_set_name_x  #224 (line in Coconut source)

                return x  #224 (line in Coconut source)



        if _coconut_match_check_7 is False:  #216 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _plain:', _coconut_match_args, _coconut_match_kwargs)  #216 (line in Coconut source)




if TYPE_CHECKING:  #227 (line in Coconut source)
    @_coconut_tco  #227 (line in Coconut source)
    def _read_items(close: str, states: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], str])], done: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]:  #227 (line in Coconut source)
        """
    Read the rest of comma-separated sequences up to close: states holds the
    partial parses (items so far, rest of the input), and done the complete
    ones. Tail-recursive, so long lists don't overflow the stack.
    """  #227 (line in Coconut source)

        if _coconut.isinstance(states, _coconut.abc.Sequence) and not _coconut.isinstance(states, (_coconut.str, _coconut.bytes)) and _coconut.len(states) == 0:  #234 (line in Coconut source)
            return done  #234 (line in Coconut source)
        return _read_items(  #235 (line in Coconut source)
            close,  #236 (line in Coconut source)
            [(acc + (x,), u) for acc, t in states for v in _after([",",], t) for x, u in _reads_prec(0, v)],  #237 (line in Coconut source)
            list(done) + [(list(acc), end) for acc, t in states for end in _after([close,], t)])  #238 (line in Coconut source)


else:  #227 (line in Coconut source)
    @_coconut_tco  #227 (line in Coconut source)
    @_coconut_match_params('0 close, states, done', {"close": 'str', "states": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], str])]', "done": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]'})  #232 (line in Coconut source)
    def _read_items(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #227 (line in Coconut source)
        """
    Read the rest of comma-separated sequences up to close: states holds the
    partial parses (items so far, rest of the input), and done the complete
    ones. Tail-recursive, so long lists don't overflow the stack.
    """  #227 (line in Coconut source)
        def _coconut_mock_2(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #227 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #227 (line in Coconut source)
        while True:  #227 (line in Coconut source)

            _coconut_match_check_8 = False  # type: _coconut.bool  #227 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #227 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #227 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #227 (line in Coconut source)
            if not _coconut_match_check_8:  #234 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #234 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #234 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[1]  #234 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #234 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list) or _coconut.isinstance(_coconut_match_temp_34, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_34) == 0):  #234 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_35  #234 (line in Coconut source)
                        if not _coconut_match_kwargs:  #234 (line in Coconut source)
                            _coconut_match_check_8 = True  #234 (line in Coconut source)
                if _coconut_match_check_8:  #234 (line in Coconut source)
                    done = _coconut_match_set_name_done  #234 (line in Coconut source)
                    if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_34, _coconut.str_like_types)):  #234 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _read_items:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #234 (line in Coconut source)

                    return done  #234 (line in Coconut source)

            if not _coconut_match_check_8:  #235 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #235 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("close" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("states" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #235 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("close")  #235 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("states")  #235 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #235 (line in Coconut source)
                    _coconut_match_set_name_close = _coconut_match_temp_36  #235 (line in Coconut source)
                    _coconut_match_set_name_states = _coconut_match_temp_37  #235 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_temp_38  #235 (line in Coconut source)
                    if not _coconut_match_kwargs:  #235 (line in Coconut source)
                        _coconut_match_check_8 = True  #235 (line in Coconut source)
                if _coconut_match_check_8:  #235 (line in Coconut source)
                    close = _coconut_match_set_name_close  #235 (line in Coconut source)
                    states = _coconut_match_set_name_states  #235 (line in Coconut source)
                    done = _coconut_match_set_name_done  #235 (line in Coconut source)

                    try:  #235 (line in Coconut source)
                        _coconut_tre_check_0 = _read_items is _coconut_recursive_func_2  #235 (line in Coconut source)
                    except _coconut.NameError:  #235 (line in Coconut source)
                        _coconut_tre_check_0 = False  #235 (line in Coconut source)
                    if _coconut_tre_check_0:  #235 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_2(close,  #235 (line in Coconut source)
                            [(acc + (x,), u) for acc, t in states for v in _after([",",], t) for x, u in _reads_prec(0, v)],  #237 (line in Coconut source)
                            list(done) + [(list(acc), end) for acc, t in states for end in _after([close,], t)])  #238 (line in Coconut source)
                        continue  #235 (line in Coconut source)
                    else:  #235 (line in Coconut source)
                        return _coconut_tail_call_of(_read_items)(  #235 (line in Coconut source)
                            close,  #236 (line in Coconut source)
                            [(acc + (x,), u) for acc, t in states for v in _after([",",], t) for x, u in _reads_prec(0, v)],  #237 (line in Coconut source)
                            list(done) + [(list(acc), end) for acc, t in states for end in _after([close,], t)])  #238 (line in Coconut source)




            if _coconut_match_check_8 is False:  #227 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _read_items:', _coconut_match_args, _coconut_match_kwargs)  #227 (line in Coconut source)
            return None  #227 (line in Coconut source)

    _coconut_recursive_func_2 = _read_items  #227 (line in Coconut source)



@_coconut_tco  #242 (line in Coconut source)
def _read_sequence(close: str, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]:  #242 (line in Coconut source)
    """Read a comma-separated sequence up to close (after the opening bracket)."""  #243 (line in Coconut source)
    if TYPE_CHECKING:  #244 (line in Coconut source)
        return [([], end) for end in _after([close,], s)] or _read_items(close, [((x,), t) for x, t in _reads_prec(0, s)], [])  #244 (line in Coconut source)
    else:  #244 (line in Coconut source)
        _coconut_tail_operand_0 = [([], end) for end in _after([close,], s)]  #244 (line in Coconut source)
        if _coconut_tail_operand_0:  #244 (line in Coconut source)
            return _coconut_tail_operand_0  #244 (line in Coconut source)
        return _coconut_tail_call_of(_read_items)(close, [((x,), t) for x, t in _reads_prec(0, s)], [])  #244 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_sequence)  #242 (line in Coconut source)


if TYPE_CHECKING:  #247 (line in Coconut source)
    def _read_constructor_args(con: T.Any, acc: T.Tuple[T.Any, ...], s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #247 (line in Coconut source)
        """Read the rest of a constructor's arguments (after the ones in acc)."""  #247 (line in Coconut source)

        _coconut_case_con_0 = con  #250 (line in Coconut source)
        if len(acc) == len(_coconut_case_con_0._fields):  #250 (line in Coconut source)
            return [(_coconut_case_con_0(*acc), s),]  #250 (line in Coconut source)
        return [r for x, t in _reads_prec(11, s) for r in _read_constructor_args(con, acc + (x,), t)]  #251 (line in Coconut source)


else:  #247 (line in Coconut source)
    @_coconut_match_params('0 con, acc, s', {"con": 'T.Any', "acc": 'T.Tuple[T.Any, ...]', "s": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #247 (line in Coconut source)
    def _read_constructor_args(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #247 (line in Coconut source)
        """Read the rest of a constructor's arguments (after the ones in acc)."""  #247 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #247 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #247 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #247 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #247 (line in Coconut source)
        if not _coconut_match_check_9:  #250 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #250 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #250 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("con")  #250 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("acc")  #250 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #250 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_39  #250 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_40  #250 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_41  #250 (line in Coconut source)
                if not _coconut_match_kwargs:  #250 (line in Coconut source)
                    _coconut_match_check_9 = True  #250 (line in Coconut source)
            if _coconut_match_check_9:  #250 (line in Coconut source)
                con = _coconut_match_set_name_con  #250 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #250 (line in Coconut source)
                s = _coconut_match_set_name_s  #250 (line in Coconut source)
                if len(acc) == len(con._fields):  #250 (line in Coconut source)

                    return [(con(*acc), s),]  #250 (line in Coconut source)
                else:  #250 (line in Coconut source)
                    _coconut_match_check_9 = False  #250 (line in Coconut source)

        if not _coconut_match_check_9:  #251 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #251 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #251 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("con")  #251 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("acc")  #251 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #251 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_42  #251 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_43  #251 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_44  #251 (line in Coconut source)
                if not _coconut_match_kwargs:  #251 (line in Coconut source)
                    _coconut_match_check_9 = True  #251 (line in Coconut source)
            if _coconut_match_check_9:  #251 (line in Coconut source)
                con = _coconut_match_set_name_con  #251 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #251 (line in Coconut source)
                s = _coconut_match_set_name_s  #251 (line in Coconut source)

                return [r for x, t in _reads_prec(11, s) for r in _read_constructor_args(con, acc + (x,), t)]  #251 (line in Coconut source)



        if _coconut_match_check_9 is False:  #247 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_constructor_args:', _coconut_match_args, _coconut_match_kwargs)  #247 (line in Coconut source)




if TYPE_CHECKING:  #254 (line in Coconut source)
    def _read_record(con: T.Any, acc: T.Tuple[T.Any, ...], s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #254 (line in Coconut source)
        """Read the rest of the {field = value, ...} part of record syntax (after the fields in acc)."""  #254 (line in Coconut source)

        _coconut_case_con_1 = con  #257 (line in Coconut source)
        if len(acc) == len(_coconut_case_con_1._fields):  #257 (line in Coconut source)
            return [(_coconut_case_con_1(*acc), t) for t in _after(["}",], s)]  #257 (line in Coconut source)
        return [  #258 (line in Coconut source)
            r  #259 (line in Coconut source)
            for t in _after(["," if acc else "{", con._fields[len(acc)], "="], s)  #260 (line in Coconut source)
            for x, u in _reads_prec(0, t)  #261 (line in Coconut source)
            for r in _read_record(con, acc + (x,), u)]  #262 (line in Coconut source)


else:  #254 (line in Coconut source)
    @_coconut_match_params('0 con, acc, s', {"con": 'T.Any', "acc": 'T.Tuple[T.Any, ...]', "s": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #254 (line in Coconut source)
    def _read_record(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #254 (line in Coconut source)
        """Read the rest of the {field = value, ...} part of record syntax (after the fields in acc)."""  #254 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #254 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #254 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #254 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #254 (line in Coconut source)
        if not _coconut_match_check_10:  #257 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #257 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #257 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("con")  #257 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("acc")  #257 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #257 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_45  #257 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_46  #257 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_47  #257 (line in Coconut source)
                if not _coconut_match_kwargs:  #257 (line in Coconut source)
                    _coconut_match_check_10 = True  #257 (line in Coconut source)
            if _coconut_match_check_10:  #257 (line in Coconut source)
                con = _coconut_match_set_name_con  #257 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #257 (line in Coconut source)
                s = _coconut_match_set_name_s  #257 (line in Coconut source)
                if len(acc) == len(con._fields):  #257 (line in Coconut source)

                    return [(con(*acc), t) for t in _after(["}",], s)]  #257 (line in Coconut source)
                else:  #257 (line in Coconut source)
                    _coconut_match_check_10 = False  #257 (line in Coconut source)

        if not _coconut_match_check_10:  #258 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #258 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #258 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("con")  #258 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("acc")  #258 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #258 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_48  #258 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_49  #258 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_50  #258 (line in Coconut source)
                if not _coconut_match_kwargs:  #258 (line in Coconut source)
                    _coconut_match_check_10 = True  #258 (line in Coconut source)
            if _coconut_match_check_10:  #258 (line in Coconut source)
                con = _coconut_match_set_name_con  #258 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #258 (line in Coconut source)
                s = _coconut_match_set_name_s  #258 (line in Coconut source)

                return [r  #259 (line in Coconut source)
                    for t in _after(["," if acc else "{", con._fields[len(acc)], "="], s)  #260 (line in Coconut source)
                    for x, u in _reads_prec(0, t)  #261 (line in Coconut source)
                    for r in _read_record(con, acc + (x,), u)]  #262 (line in Coconut source)



        if _coconut_match_check_10 is False:  #254 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_record:', _coconut_match_args, _coconut_match_kwargs)  #254 (line in Coconut source)




if TYPE_CHECKING:  #266 (line in Coconut source)
    @_coconut_tco  #266 (line in Coconut source)
    def _read_constructor(d: int, con: T.Any, rest: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #266 (line in Coconut source)

        _coconut_case_con_2 = con  #268 (line in Coconut source)
        if not _coconut_case_con_2._fields:  #268 (line in Coconut source)
            return [(_coconut_case_con_2(), rest),]  #268 (line in Coconut source)
        _coconut_case_con_3 = con  #269 (line in Coconut source)
        if getattr(_coconut_case_con_3, "__record_syntax__", False) and d <= 11:  #269 (line in Coconut source)
            return _read_record(_coconut_case_con_3, (), rest)  #269 (line in Coconut source)
        _coconut_case_con_4 = _coconut_sentinel  #270 (line in Coconut source)
        if d <= 10:  #270 (line in Coconut source)
            return _read_constructor_args(_coconut_case_con_4, (), rest)  #270 (line in Coconut source)
        return []  #271 (line in Coconut source)


else:  #266 (line in Coconut source)
    @_coconut_tco  #266 (line in Coconut source)
    @_coconut_match_params('0 d, con, rest', {"d": 'int', "con": 'T.Any', "rest": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #267 (line in Coconut source)
    def _read_constructor(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #266 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #266 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #266 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #266 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #266 (line in Coconut source)
        if not _coconut_match_check_11:  #268 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #268 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #268 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("con")  #268 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #268 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_51  #268 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_52  #268 (line in Coconut source)
                if not _coconut_match_kwargs:  #268 (line in Coconut source)
                    _coconut_match_check_11 = True  #268 (line in Coconut source)
            if _coconut_match_check_11:  #268 (line in Coconut source)
                con = _coconut_match_set_name_con  #268 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #268 (line in Coconut source)
                if not con._fields:  #268 (line in Coconut source)

                    return [(con(), rest),]  #268 (line in Coconut source)
                else:  #268 (line in Coconut source)
                    _coconut_match_check_11 = False  #268 (line in Coconut source)

        if not _coconut_match_check_11:  #269 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #269 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #269 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #269 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("con")  #269 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #269 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_53  #269 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_54  #269 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_55  #269 (line in Coconut source)
                if not _coconut_match_kwargs:  #269 (line in Coconut source)
                    _coconut_match_check_11 = True  #269 (line in Coconut source)
            if _coconut_match_check_11:  #269 (line in Coconut source)
                d = _coconut_match_set_name_d  #269 (line in Coconut source)
                con = _coconut_match_set_name_con  #269 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #269 (line in Coconut source)
                if getattr(con, "__record_syntax__", False) and d <= 11:  #269 (line in Coconut source)

                    return _coconut_tail_call_of(_read_record)(con, (), rest)  #269 (line in Coconut source)
                else:  #269 (line in Coconut source)
                    _coconut_match_check_11 = False  #269 (line in Coconut source)

        if not _coconut_match_check_11:  #270 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #270 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #270 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #270 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("con")  #270 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #270 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_56  #270 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_57  #270 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_58  #270 (line in Coconut source)
                if not _coconut_match_kwargs:  #270 (line in Coconut source)
                    _coconut_match_check_11 = True  #270 (line in Coconut source)
            if _coconut_match_check_11:  #270 (line in Coconut source)
                d = _coconut_match_set_name_d  #270 (line in Coconut source)
                con = _coconut_match_set_name_con  #270 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #270 (line in Coconut source)
                if d <= 10:  #270 (line in Coconut source)

                    return _coconut_tail_call_of(_read_constructor_args)(con, (), rest)  #270 (line in Coconut source)
                else:  #270 (line in Coconut source)
                    _coconut_match_check_11 = False  #270 (line in Coconut source)

        if not _coconut_match_check_11:  #271 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #271 (line in Coconut source)
            if _coconut_match_args_len == 3:  #271 (line in Coconut source)
                if not _coconut_match_kwargs:  #271 (line in Coconut source)
                    _coconut_match_check_11 = True  #271 (line in Coconut source)
            if _coconut_match_check_11:  #271 (line in Coconut source)

                return []  #271 (line in Coconut source)



        if _coconut_match_check_11 is False:  #266 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_constructor:', _coconut_match_args, _coconut_match_kwargs)  #266 (line in Coconut source)




if TYPE_CHECKING:  #274 (line in Coconut source)
    @_coconut_tco  #274 (line in Coconut source)
    def _read_token(d: int, token: str, rest: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #274 (line in Coconut source)
        """Read the value that starts with token (with rest after it) at precedence d."""  #274 (line in Coconut source)

        if token == "":  #277 (line in Coconut source)
            return []  #277 (line in Coconut source)
        if token == "(":  #278 (line in Coconut source)
            return [(items[0] if len(items) == 1 else tuple(items), t) for items, t in _read_sequence(")", rest)]  #279 (line in Coconut source)
        if token == "[":  #281 (line in Coconut source)
            return _read_sequence("]", rest)  #281 (line in Coconut source)
        if token[0].isdigit():  #282 (line in Coconut source)
            return [(_read_number_token(token), rest),]  #282 (line in Coconut source)
        if token == "-":  #283 (line in Coconut source)
            if d <= 6:  #283 (line in Coconut source)
                return [(-x, t) for x, t in _read_atom(7, rest) if (isinstance)(x, (int, float, _Fraction))]  #283 (line in Coconut source)
        _coconut_case_item_14 = token  #284 (line in Coconut source)
        if _coconut.bool():  #284 (line in Coconut source)
            _coconut_case_body_0 = _coconut_sentinel  #284 (line in Coconut source)
            return [(val, rest) for val, _ in _read_string_body((), _coconut_case_body_0)]  #284 (line in Coconut source)
        _coconut_case_item_15 = token  #285 (line in Coconut source)
        if _coconut.bool():  #285 (line in Coconut source)
            _coconut_case_body_1 = _coconut_sentinel  #285 (line in Coconut source)
            return [(c, rest) for c, _ in readLitChar(_coconut_case_body_1[:-1])]  #285 (line in Coconut source)
        if (token == "True" or token == "False"):  #286 (line in Coconut source)
            _coconut_case_token_0 = token  #286 (line in Coconut source)
            return [(_coconut_case_token_0 == "True", rest),]  #286 (line in Coconut source)
        if token == "fromList":  #287 (line in Coconut source)
            if d <= 10:  #287 (line in Coconut source)
                return [(_from_list(items), t)  #288 (line in Coconut source)
                    for items, t in _reads_prec(11, rest)  #289 (line in Coconut source)
                    if (isinstance)(items, list)]  #290 (line in Coconut source)
        if (token == "NaN" or token == "Infinity"):  #292 (line in Coconut source)
            _coconut_case_token_1 = token  #292 (line in Coconut source)
            return [(float(_coconut_case_token_1.lower().replace("infinity", "inf")), rest),]  #292 (line in Coconut source)
        return next(filter(bool, (  #293 (line in Coconut source)
            [r for con in cons for r in _read_constructor(d, con, rest)] for cons in _constructors_named(token))), [])  #294 (line in Coconut source)


else:  #274 (line in Coconut source)
    @_coconut_tco  #274 (line in Coconut source)
    @_coconut_match_params('0 d, token, rest', {"d": 'int', "token": 'str', "rest": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #275 (line in Coconut source)
    def _read_token(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #274 (line in Coconut source)
        """Read the value that starts with token (with rest after it) at precedence d."""  #274 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #274 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #274 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #274 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #274 (line in Coconut source)
        if not _coconut_match_check_12:  #277 (line in Coconut source)
            if _coconut_match_args_len == 3:  #277 (line in Coconut source)
                if _coconut_match_args[1] == "":  #277 (line in Coconut source)
                    if not _coconut_match_kwargs:  #277 (line in Coconut source)
                        _coconut_match_check_12 = True  #277 (line in Coconut source)
            if _coconut_match_check_12:  #277 (line in Coconut source)

                return []  #277 (line in Coconut source)

        if not _coconut_match_check_12:  #278 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #278 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #278 (line in Coconut source)
                if _coconut_match_args[1] == "(":  #278 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #278 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_59  #278 (line in Coconut source)
                    if not _coconut_match_kwargs:  #278 (line in Coconut source)
                        _coconut_match_check_12 = True  #278 (line in Coconut source)
            if _coconut_match_check_12:  #278 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #278 (line in Coconut source)

                return [(items[0] if len(items) == 1 else tuple(items), t) for items, t in _read_sequence(")", rest)]  #279 (line in Coconut source)

        if not _coconut_match_check_12:  #281 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #281 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #281 (line in Coconut source)
                if _coconut_match_args[1] == "[":  #281 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #281 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_60  #281 (line in Coconut source)
                    if not _coconut_match_kwargs:  #281 (line in Coconut source)
                        _coconut_match_check_12 = True  #281 (line in Coconut source)
            if _coconut_match_check_12:  #281 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #281 (line in Coconut source)

                return _coconut_tail_call_of(_read_sequence)("]", rest)  #281 (line in Coconut source)

        if not _coconut_match_check_12:  #282 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #282 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("token" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #282 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("token")  #282 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #282 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_61  #282 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_62  #282 (line in Coconut source)
                if not _coconut_match_kwargs:  #282 (line in Coconut source)
                    _coconut_match_check_12 = True  #282 (line in Coconut source)
            if _coconut_match_check_12:  #282 (line in Coconut source)
                token = _coconut_match_set_name_token  #282 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #282 (line in Coconut source)
                if token[0].isdigit():  #282 (line in Coconut source)

                    return [(_read_number_token(token), rest),]  #282 (line in Coconut source)
                else:  #282 (line in Coconut source)
                    _coconut_match_check_12 = False  #282 (line in Coconut source)

        if not _coconut_match_check_12:  #283 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #283 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("d" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #283 (line in Coconut source)
                if _coconut_match_args[1] == "-":  #283 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #283 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #283 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_63  #283 (line in Coconut source)
                    if not _coconut_match_kwargs:  #283 (line in Coconut source)
                        _coconut_match_check_12 = True  #283 (line in Coconut source)
            if _coconut_match_check_12:  #283 (line in Coconut source)
                d = _coconut_match_set_name_d  #283 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #283 (line in Coconut source)
                if d <= 6:  #283 (line in Coconut source)

                    return [(-x, t) for x, t in _read_atom(7, rest) if (isinstance)(x, (int, float, _Fraction))]  #283 (line in Coconut source)
                else:  #283 (line in Coconut source)
                    _coconut_match_check_12 = False  #283 (line in Coconut source)

        if not _coconut_match_check_12:  #284 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #284 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #284 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith('"')):  #284 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #284 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_args[1][1:]  #284 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_64  #284 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_65  #284 (line in Coconut source)
                    if not _coconut_match_kwargs:  #284 (line in Coconut source)
                        _coconut_match_check_12 = True  #284 (line in Coconut source)
            if _coconut_match_check_12:  #284 (line in Coconut source)
                body = _coconut_match_set_name_body  #284 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #284 (line in Coconut source)

                return [(val, rest) for val, _ in _read_string_body((), body)]  #284 (line in Coconut source)

        if not _coconut_match_check_12:  #285 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #285 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #285 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith("'")):  #285 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #285 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_args[1][1:]  #285 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_66  #285 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_67  #285 (line in Coconut source)
                    if not _coconut_match_kwargs:  #285 (line in Coconut source)
                        _coconut_match_check_12 = True  #285 (line in Coconut source)
            if _coconut_match_check_12:  #285 (line in Coconut source)
                body = _coconut_match_set_name_body  #285 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #285 (line in Coconut source)

                return [(c, rest) for c, _ in readLitChar(body[:-1])]  #285 (line in Coconut source)

        if not _coconut_match_check_12:  #286 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #286 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("token" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #286 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("token")  #286 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #286 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_68  #286 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_69  #286 (line in Coconut source)
                if not _coconut_match_kwargs:  #286 (line in Coconut source)
                    _coconut_match_check_12 = True  #286 (line in Coconut source)
            if _coconut_match_check_12:  #286 (line in Coconut source)
                _coconut_match_check_12 = False  #286 (line in Coconut source)
                if not _coconut_match_check_12:  #286 (line in Coconut source)
                    if _coconut_match_temp_68 == "True":  #286 (line in Coconut source)
                        _coconut_match_check_12 = True  #286 (line in Coconut source)

                if not _coconut_match_check_12:  #286 (line in Coconut source)
                    if _coconut_match_temp_68 == "False":  #286 (line in Coconut source)
                        _coconut_match_check_12 = True  #286 (line in Coconut source)


            if _coconut_match_check_12:  #286 (line in Coconut source)
                token = _coconut_match_set_name_token  #286 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #286 (line in Coconut source)

                return [(token == "True", rest),]  #286 (line in Coconut source)

        if not _coconut_match_check_12:  #287 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #287 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("d" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #287 (line in Coconut source)
                if _coconut_match_args[1] == "fromList":  #287 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #287 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #287 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_70  #287 (line in Coconut source)
                    if not _coconut_match_kwargs:  #287 (line in Coconut source)
                        _coconut_match_check_12 = True  #287 (line in Coconut source)
            if _coconut_match_check_12:  #287 (line in Coconut source)
                d = _coconut_match_set_name_d  #287 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #287 (line in Coconut source)
                if d <= 10:  #287 (line in Coconut source)

                    return [(_from_list(items), t)  #288 (line in Coconut source)
                        for items, t in _reads_prec(11, rest)  #289 (line in Coconut source)
                        if (isinstance)(items, list)]  #290 (line in Coconut source)
                else:  #287 (line in Coconut source)
                    _coconut_match_check_12 = False  #287 (line in Coconut source)

        if not _coconut_match_check_12:  #292 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #292 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("token" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #292 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("token")  #292 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #292 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_71  #292 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_72  #292 (line in Coconut source)
                if not _coconut_match_kwargs:  #292 (line in Coconut source)
                    _coconut_match_check_12 = True  #292 (line in Coconut source)
            if _coconut_match_check_12:  #292 (line in Coconut source)
                _coconut_match_check_12 = False  #292 (line in Coconut source)
                if not _coconut_match_check_12:  #292 (line in Coconut source)
                    if _coconut_match_temp_71 == "NaN":  #292 (line in Coconut source)
                        _coconut_match_check_12 = True  #292 (line in Coconut source)

                if not _coconut_match_check_12:  #292 (line in Coconut source)
                    if _coconut_match_temp_71 == "Infinity":  #292 (line in Coconut source)
                        _coconut_match_check_12 = True  #292 (line in Coconut source)


            if _coconut_match_check_12:  #292 (line in Coconut source)
                token = _coconut_match_set_name_token  #292 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #292 (line in Coconut source)

                return [(float(token.lower().replace("infinity", "inf")), rest),]  #292 (line in Coconut source)

        if not _coconut_match_check_12:  #293 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #293 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("token" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #293 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #293 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("token")  #293 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #293 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_73  #293 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_74  #293 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_75  #293 (line in Coconut source)
                if not _coconut_match_kwargs:  #293 (line in Coconut source)
                    _coconut_match_check_12 = True  #293 (line in Coconut source)
            if _coconut_match_check_12:  #293 (line in Coconut source)
                d = _coconut_match_set_name_d  #293 (line in Coconut source)
                token = _coconut_match_set_name_token  #293 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #293 (line in Coconut source)

                return next(filter(bool, (  #293 (line in Coconut source)
                    [r for con in cons for r in _read_constructor(d, con, rest)] for cons in _constructors_named(token))), [])  #294 (line in Coconut source)



        if _coconut_match_check_12 is False:  #274 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_token:', _coconut_match_args, _coconut_match_kwargs)  #274 (line in Coconut source)




def _read_atom(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #298 (line in Coconut source)
    return [r for token, rest in lex(s) for r in _read_token(d, token, rest)]  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_atom)  #298 (line in Coconut source)


if TYPE_CHECKING:  #302 (line in Coconut source)
    def _read_operators(d: int, x: T.Any, t: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #302 (line in Coconut source)
        """Read any operators (%, :+, and infix constructors) that follow x."""  #302 (line in Coconut source)

        _coconut_case_item_16 = x  #305 (line in Coconut source)
        if _coconut.bool():  #305 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_16, int)  #305 (line in Coconut source)
            _coconut_case_x_6 = _coconut_case_item_16  #305 (line in Coconut source)
            if d <= 7 and _after(["%",], t):  #305 (line in Coconut source)
                return [(_Fraction(_coconut_case_x_6, y), v) for u in _after(["%",], t) for y, v in _read_atom(8, u) if (isinstance)(y, int)]  #306 (line in Coconut source)
        _coconut_case_item_17 = x  #308 (line in Coconut source)
        if _coconut.bool():  #308 (line in Coconut source)
            _coconut_case_x_7 = _coconut_sentinel  #308 (line in Coconut source)
            if d <= 6 and _after([":+",], t):  #308 (line in Coconut source)
                return [(complex(_coconut_case_x_7, y), v) for u in _after([":+",], t) for y, v in _reads_prec(7, u) if (isinstance)(y, (int, float))]  #309 (line in Coconut source)
        _coconut_case_x_8 = _coconut_sentinel  #311 (line in Coconut source)
        return (next)((  #311 (line in Coconut source)
            [(con(_coconut_case_x_8, y), v) for u in after_op for y, v in _reads_prec(prec + 1, u)]  #312 (line in Coconut source)
            for op, (prec, con) in readable_infix_constructors.items()  #313 (line in Coconut source)
            if d <= prec  #314 (line in Coconut source)
            for after_op in (_after([op,], t),)  #315 (line in Coconut source)
            if after_op), [(_coconut_case_x_8, t),])  #316 (line in Coconut source)


else:  #302 (line in Coconut source)
    @_coconut_match_params('0 d, x, t', {"d": 'int', "x": 'T.Any', "t": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #302 (line in Coconut source)
    def _read_operators(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #302 (line in Coconut source)
        """Read any operators (%, :+, and infix constructors) that follow x."""  #302 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #302 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #302 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #302 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #302 (line in Coconut source)
        if not _coconut_match_check_13:  #305 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #305 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("t" in _coconut_match_kwargs)):  #305 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #305 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #305 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t")  #305 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_76  #305 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_78  #305 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_77, int):  #305 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_77  #305 (line in Coconut source)
                    if not _coconut_match_kwargs:  #305 (line in Coconut source)
                        _coconut_match_check_13 = True  #305 (line in Coconut source)
            if _coconut_match_check_13:  #305 (line in Coconut source)
                d = _coconut_match_set_name_d  #305 (line in Coconut source)
                x = _coconut_match_set_name_x  #305 (line in Coconut source)
                t = _coconut_match_set_name_t  #305 (line in Coconut source)
                if d <= 7 and _after(["%",], t):  #305 (line in Coconut source)

                    return [(_Fraction(x, y), v) for u in _after(["%",], t) for y, v in _read_atom(8, u) if (isinstance)(y, int)]  #306 (line in Coconut source)
                else:  #305 (line in Coconut source)
                    _coconut_match_check_13 = False  #305 (line in Coconut source)

        if not _coconut_match_check_13:  #308 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #308 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("t" in _coconut_match_kwargs)):  #308 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #308 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #308 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t")  #308 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_79  #308 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_81  #308 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_80, (int, float)):  #308 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_80  #308 (line in Coconut source)
                    if not _coconut_match_kwargs:  #308 (line in Coconut source)
                        _coconut_match_check_13 = True  #308 (line in Coconut source)
            if _coconut_match_check_13:  #308 (line in Coconut source)
                d = _coconut_match_set_name_d  #308 (line in Coconut source)
                x = _coconut_match_set_name_x  #308 (line in Coconut source)
                t = _coconut_match_set_name_t  #308 (line in Coconut source)
                if d <= 6 and _after([":+",], t):  #308 (line in Coconut source)

                    return [(complex(x, y), v) for u in _after([":+",], t) for y, v in _reads_prec(7, u) if (isinstance)(y, (int, float))]  #309 (line in Coconut source)
                else:  #308 (line in Coconut source)
                    _coconut_match_check_13 = False  #308 (line in Coconut source)

        if not _coconut_match_check_13:  #311 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #311 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("t" in _coconut_match_kwargs)):  #311 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #311 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #311 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t")  #311 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_82  #311 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_83  #311 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_84  #311 (line in Coconut source)
                if not _coconut_match_kwargs:  #311 (line in Coconut source)
                    _coconut_match_check_13 = True  #311 (line in Coconut source)
            if _coconut_match_check_13:  #311 (line in Coconut source)
                d = _coconut_match_set_name_d  #311 (line in Coconut source)
                x = _coconut_match_set_name_x  #311 (line in Coconut source)
                t = _coconut_match_set_name_t  #311 (line in Coconut source)

                return (next)((  #317 (line in Coconut source)
                    [(con(x, y), v) for u in after_op for y, v in _reads_prec(prec + 1, u)]  #312 (line in Coconut source)
                    for op, (prec, con) in readable_infix_constructors.items()  #313 (line in Coconut source)
                    if d <= prec  #314 (line in Coconut source)
                    for after_op in (_after([op,], t),)  #315 (line in Coconut source)
                    if after_op), [(x, t),])  #316 (line in Coconut source)



        if _coconut_match_check_13 is False:  #302 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_operators:', _coconut_match_args, _coconut_match_kwargs)  #302 (line in Coconut source)




def _reads_prec(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #320 (line in Coconut source)
    """readsPrec, whose dicts and sets still know the lists that they were read from."""  #321 (line in Coconut source)
    return (  #322 (line in Coconut source)
        [r for x, t in _read_atom(d, s) for r in _read_operators(d, x, t)]  #323 (line in Coconut source)
        or [(x, v) for t in _after(["(",], s) for x, u in _reads_prec(0, t) for v in _after([")",], u)])  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reads_prec)  #320 (line in Coconut source)


@_coconut_tco  #328 (line in Coconut source)
def readsPrec(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #328 (line in Coconut source)
    """
    readsPrec :: Read a => Int -> ReadS a
    -- d is the operator precedence of the enclosing context (0-11)
    """  #332 (line in Coconut source)
    if "fromList" in s:  #333 (line in Coconut source)
        return [(_plain(x), t) for x, t in _reads_prec(d, s)]  #333 (line in Coconut source)
    return _coconut_tail_call_of(_reads_prec)(d, s)  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readsPrec)  #328 (line in Coconut source)


@_coconut_tco  #336 (line in Coconut source)
def reads(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #336 (line in Coconut source)
    """
    reads :: Read a => ReadS a
    """  #339 (line in Coconut source)
    return _coconut_tail_call_of(readsPrec)(0, s)  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reads)  #336 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #343 (line in Coconut source)

def readParen(mandatory: bool, g: ReadS[_coconut_typevar_A_1]) -> ReadS[_coconut_typevar_A_1]:  #343 (line in Coconut source)
    """
    readParen :: Bool -> ReadS a -> ReadS a
    -- readParen(True, g) reads what g reads inside of mandatory parentheses,
    --  and readParen(False, g) inside of optional ones
    """  #348 (line in Coconut source)

    def optional(r: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_1, str])]:  #350 (line in Coconut source)
        return list(g(r)) + list(mandatory_(r))  #351 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(optional, None, lambda: {"str": lambda: str, "_coconut": lambda: _coconut, "_coconut_typevar_A_1": lambda: _coconut_typevar_A_1})  #350 (line in Coconut source)


    def mandatory_(r: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_1, str])]:  #353 (line in Coconut source)
        return [(x, v) for s in _after(["(",], r) for x, t in optional(s) for v in _after([")",], t)]  #354 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(mandatory_, None, lambda: {"str": lambda: str, "_coconut": lambda: _coconut, "_coconut_typevar_A_1": lambda: _coconut_typevar_A_1})  #353 (line in Coconut source)


    return mandatory_ if mandatory else optional  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readParen)  #343 (line in Coconut source)


def readList(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]:  #359 (line in Coconut source)
    """
    readList :: Read a => ReadS [a]
    """  #362 (line in Coconut source)
    return [r for r in reads(s) if (isinstance)(r[0], list)]  #363 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readList)  #359 (line in Coconut source)


def _mismatch(x: T.Any, typ: T.Any) -> T.Never:  #366 (line in Coconut source)
    raise ValueError(f"Prelude.read: no parse (expected {getattr(typ, '__name__', typ)} but got {x!r})")  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mismatch)  #366 (line in Coconut source)


@_coconut_tco  #370 (line in Coconut source)
def _convert(x: T.Any, typ: T.Any) -> T.Any:  #370 (line in Coconut source)
    """What was read as x, as a typ."""  #371 (line in Coconut source)
    if typ is None:  #372 (line in Coconut source)
        return _coconut_tail_call_of(_plain)(x)  #373 (line in Coconut source)
    origin, args = type_parts(typ)  #374 (line in Coconut source)
    return _coconut_tail_call_of(_convert_to)(x, origin, args, typ)  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_convert)  #370 (line in Coconut source)


def _is_kind(origin: T.Any, kinds: T.Any) -> bool:  #378 (line in Coconut source)
    return (isinstance)(origin, type) and (issubclass)(origin, kinds)  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_kind)  #378 (line in Coconut source)


if TYPE_CHECKING:  #382 (line in Coconut source)
    @_coconut_tco  #382 (line in Coconut source)
    def _convert_to(x: T.Any, origin: T.Any, args: T.Tuple[T.Any, ...], typ: T.Any) -> T.Any:  #382 (line in Coconut source)
        """_convert, for a type with this origin and these arguments."""  #382 (line in Coconut source)

        if _coconut.bool():  #385 (line in Coconut source)
            return _plain(x)  #385 (line in Coconut source)
        _coconut_case_item_18 = x  #386 (line in Coconut source)
        if _coconut.bool():  #386 (line in Coconut source)
            _coconut_case_x_9 = _coconut_sentinel  #386 (line in Coconut source)
            _coconut_case_origin_0 = origin  #386 (line in Coconut source)
            if (defines)(_coconut_case_origin_0, "__fromList__"):  #386 (line in Coconut source)
                _coconut_where_elem_0 = tuple[args] if len(args) > 1 else args[0] if args else None  # type: ignore  #388 (line in Coconut source)
# (going through repr takes a float as the number that was written)
                return method(_coconut_case_origin_0, "__fromList__")([_convert(y, _coconut_where_elem_0) for y in _coconut_case_x_9.listed])  #387 (line in Coconut source)

        _coconut_case_item_19 = x  #390 (line in Coconut source)
        if _coconut.bool():  #390 (line in Coconut source)
            _coconut_case_x_10 = _coconut_case_origin_1 = _coconut_sentinel  #390 (line in Coconut source)
            if (defines)(_coconut_case_origin_1, "__fromRational__"):  #390 (line in Coconut source)
                return method(_coconut_case_origin_1, "__fromRational__")(_Fraction(repr(_coconut_case_x_10)))  #391 (line in Coconut source)
        if _coconut.bool():  #392 (line in Coconut source)
            _coconut_case_x_11 = _coconut_sentinel  #392 (line in Coconut source)
            return _convert_to_any(_coconut_case_x_11, args, typ)  #392 (line in Coconut source)
        _coconut_case_item_20 = x  #393 (line in Coconut source)
        if _coconut.bool():  #393 (line in Coconut source)
            _coconut_case_x_12 = _coconut_case_origin_2 = _coconut_sentinel  #393 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_20, bool)  #393 (line in Coconut source)
            _coconut_case_typ_0 = typ  #393 (line in Coconut source)
            if _coconut_case_origin_2 in (int, float, complex):  #393 (line in Coconut source)
                return _mismatch(_coconut_case_x_12, _coconut_case_typ_0)  #393 (line in Coconut source)
        _coconut_case_item_21 = x  #394 (line in Coconut source)
        if _coconut.bool():  #394 (line in Coconut source)
            _coconut_case_x_13 = _coconut_case_origin_3 = _coconut_sentinel  #394 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_21, int)  #394 (line in Coconut source)
            if _is_kind(_coconut_case_origin_3, (float, _Fraction)):  #394 (line in Coconut source)
                return _coconut_case_origin_3(_coconut_case_x_13)  #394 (line in Coconut source)
        _coconut_case_item_22 = x  #395 (line in Coconut source)
        if _coconut.bool():  #395 (line in Coconut source)
            _coconut_case_x_14 = _coconut_case_origin_4 = _coconut_sentinel  #395 (line in Coconut source)
            if _is_kind(_coconut_case_origin_4, complex):  #395 (line in Coconut source)
                return complex(_coconut_case_x_14)  #395 (line in Coconut source)
        _coconut_case_item_23 = x  #396 (line in Coconut source)
        if _coconut.bool():  #396 (line in Coconut source)
            _coconut_case_x_15 = _coconut_case_origin_5 = _coconut_sentinel  #396 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_23, int)  #396 (line in Coconut source)
            _coconut_case_typ_1 = typ  #396 (line in Coconut source)
            if _is_kind(_coconut_case_origin_5, int) and _coconut_case_origin_5 not in (int, bool):  #396 (line in Coconut source)
                try:  #397 (line in Coconut source)
                    return _coconut_case_origin_5(_coconut_case_x_15)  #398 (line in Coconut source)
                except (ArithmeticError, ValueError):  #399 (line in Coconut source)
                    _mismatch(_coconut_case_x_15, _coconut_case_typ_1)  #400 (line in Coconut source)
# Python has several types for what Haskell would write as a list

                return None  #396 (line in Coconut source)
        _coconut_case_item_24 = x  #402 (line in Coconut source)
        _coconut_case_item_25 = origin  #402 (line in Coconut source)
        _coconut_case_item_26 = args  #402 (line in Coconut source)
        if _coconut.bool():  #402 (line in Coconut source)
            _coconut_case_x_16 = _coconut_sentinel  #402 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_24, list)  #402 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_26, _coconut.abc.Sequence)  #402 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_26) == 2  #402 (line in Coconut source)
            _coconut_case_item_27 = _coconut_case_item_26[1]  # pyright: ignore[reportGeneralTypeIssues]  #402 (line in Coconut source)
            _coconut_case_elem_0 = _coconut_case_item_26[0]  # pyright: ignore[reportGeneralTypeIssues]  #402 (line in Coconut source)
            return tuple((_convert(y, _coconut_case_elem_0) for y in _coconut_case_x_16))  #402 (line in Coconut source)
        _coconut_case_item_28 = origin  #403 (line in Coconut source)
        if _coconut.bool():  #403 (line in Coconut source)
            _coconut_case_x_17 = _coconut_sentinel  #403 (line in Coconut source)
            _coconut_case_typ_2 = typ  #403 (line in Coconut source)
            if type(_coconut_case_x_17) is tuple and args and args[-1] is not ...:  #403 (line in Coconut source)
                return tuple(map(_convert, _coconut_case_x_17, args)) if len(_coconut_case_x_17) == len(args) else _mismatch(_coconut_case_x_17, _coconut_case_typ_2)  #404 (line in Coconut source)
        _coconut_case_item_29 = x  #405 (line in Coconut source)
        _coconut_case_item_30 = args  #405 (line in Coconut source)
        if _coconut.bool():  #405 (line in Coconut source)
            _coconut_case_x_18 = _coconut_case_origin_6 = _coconut_sentinel  #405 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_29, list)  #405 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_30, _coconut.abc.Sequence)  #405 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_30) == 1  #405 (line in Coconut source)
            _coconut_case_elem_1 = _coconut_case_item_30[0]  # pyright: ignore[reportGeneralTypeIssues]  #405 (line in Coconut source)
            if _is_kind(list, _coconut_case_origin_6):  #405 (line in Coconut source)
                return [_convert(y, _coconut_case_elem_1) for y in _coconut_case_x_18]  #405 (line in Coconut source)
# (the items of a set of pairs look like those of a dict)
        _coconut_case_item_31 = x  #407 (line in Coconut source)
        if _coconut.bool():  #407 (line in Coconut source)
            _coconut_case_x_19 = _coconut_case_origin_7 = _coconut_case_args_0 = _coconut_sentinel  #407 (line in Coconut source)
            if _is_kind(_coconut_case_origin_7, _Set):  #407 (line in Coconut source)
                return (  #408 (line in Coconut source)
                    (frozenset if _coconut_case_origin_7 is frozenset else ident))(  #409 (line in Coconut source)
                    {_convert(y, elem) for y in _coconut_case_x_19.listed for elem in _coconut_case_args_0 or (None,)})  #408 (line in Coconut source)
        _coconut_case_item_32 = x  #411 (line in Coconut source)
        if _coconut.bool():  #411 (line in Coconut source)
            _coconut_case_x_20 = _coconut_case_origin_8 = _coconut_case_args_1 = _coconut_sentinel  #411 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_32, dict)  #411 (line in Coconut source)
            if _is_kind(_coconut_case_origin_8, _Mapping):  #411 (line in Coconut source)
                _coconut_where_key_0, _coconut_where_value_0 = _coconut_case_args_1 or (None, None)  #413 (line in Coconut source)
                return ((frozendict if _coconut_case_origin_8 is frozendict else ident))({_convert(k, _coconut_where_key_0): _convert(v, _coconut_where_value_0) for k, v in _coconut_case_x_20.items()})  #412 (line in Coconut source)

        _coconut_case_x_21 = _coconut_case_origin_9 = _coconut_case_args_2 = _coconut_sentinel  #414 (line in Coconut source)
        if (hasattr)(_coconut_case_x_21, "_fields") and _is_kind(type(_coconut_case_x_21), _coconut_case_origin_9):  #414 (line in Coconut source)
            return type(_coconut_case_x_21)(*map(_convert, tuple.__iter__(_coconut_case_x_21), _types_of_fields(type(_coconut_case_x_21), _coconut_case_args_2, _coconut_case_origin_9)))  #415 (line in Coconut source)
        _coconut_case_item_33 = origin  #416 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(type, _coconut.typing.cast(type, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #416 (line in Coconut source)
        if _coconut.bool():  #416 (line in Coconut source)
            _coconut_case_x_22 = _coconut_case_origin_10 = _coconut_sentinel  #416 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_33, _coconut_case_instance_2)  #416 (line in Coconut source)
            _coconut_case_typ_3 = typ  #416 (line in Coconut source)
            if not getattr(_coconut_case_origin_10, "_is_protocol", False):  #416 (line in Coconut source)
                return _coconut_case_x_22 if (isinstance)(_coconut_case_x_22, _coconut_case_origin_10) else _mismatch(_coconut_case_x_22, _coconut_case_typ_3)  #417 (line in Coconut source)
# a type variable, or something else that a value can't be checked against
        _coconut_case_x_23 = _coconut_sentinel  #419 (line in Coconut source)
        return _plain(_coconut_case_x_23)  #419 (line in Coconut source)


else:  #382 (line in Coconut source)
    @_coconut_tco  #382 (line in Coconut source)
    @_coconut_match_params('0 x, origin, args, typ', {"x": 'T.Any', "origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "typ": 'T.Any', "return": 'T.Any'})  #383 (line in Coconut source)
    def _convert_to(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #382 (line in Coconut source)
        """_convert, for a type with this origin and these arguments."""  #382 (line in Coconut source)

        _coconut_match_check_14 = False  # type: _coconut.bool  #382 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #382 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #382 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #382 (line in Coconut source)
        if not _coconut_match_check_14:  #385 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs):  #385 (line in Coconut source)
                if _coconut_match_args[1] == T.Any:  #385 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #385 (line in Coconut source)
                    if not _coconut_match_kwargs:  #385 (line in Coconut source)
                        _coconut_match_check_14 = True  #385 (line in Coconut source)
            if _coconut_match_check_14:  #385 (line in Coconut source)
                x = _coconut_match_set_name_x  #385 (line in Coconut source)

                return _coconut_tail_call_of(_plain)(x)  #385 (line in Coconut source)

        if not _coconut_match_check_14:  #386 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #386 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (_ListedDict, _ListedSet)):  #386 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #386 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #386 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[2]  #386 (line in Coconut source)
                    if not _coconut_match_kwargs:  #386 (line in Coconut source)
                        _coconut_match_check_14 = True  #386 (line in Coconut source)
            if _coconut_match_check_14:  #386 (line in Coconut source)
                x = _coconut_match_set_name_x  #386 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #386 (line in Coconut source)
                args = _coconut_match_set_name_args  #386 (line in Coconut source)
                if (defines)(origin, "__fromList__"):  #386 (line in Coconut source)

                    _coconut_where_elem_0 = tuple[args] if len(args) > 1 else args[0] if args else None  # type: ignore  #388 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__fromList__"))([_convert(y, _coconut_where_elem_0) for y in x.listed])  #387 (line in Coconut source)

                else:  #386 (line in Coconut source)
                    _coconut_match_check_14 = False  #386 (line in Coconut source)

        if not _coconut_match_check_14:  #390 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #390 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (int, float)):  #390 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #390 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #390 (line in Coconut source)
                    if not _coconut_match_kwargs:  #390 (line in Coconut source)
                        _coconut_match_check_14 = True  #390 (line in Coconut source)
            if _coconut_match_check_14:  #390 (line in Coconut source)
                x = _coconut_match_set_name_x  #390 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #390 (line in Coconut source)
                if (defines)(origin, "__fromRational__"):  #390 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__fromRational__"))(_Fraction(repr(x)))  #391 (line in Coconut source)
                else:  #390 (line in Coconut source)
                    _coconut_match_check_14 = False  #390 (line in Coconut source)

        if not _coconut_match_check_14:  #392 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #392 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("x" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("typ" in _coconut_match_kwargs)):  #392 (line in Coconut source)
                if _coconut_match_args[1] == T.Union:  #392 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #392 (line in Coconut source)
                    _coconut_match_temp_85 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #392 (line in Coconut source)
                    _coconut_match_temp_86 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("typ")  #392 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_85  #392 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_match_temp_86  #392 (line in Coconut source)
                    if not _coconut_match_kwargs:  #392 (line in Coconut source)
                        _coconut_match_check_14 = True  #392 (line in Coconut source)
            if _coconut_match_check_14:  #392 (line in Coconut source)
                x = _coconut_match_set_name_x  #392 (line in Coconut source)
                args = _coconut_match_set_name_args  #392 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #392 (line in Coconut source)

                return _coconut_tail_call_of(_convert_to_any)(x, args, typ)  #392 (line in Coconut source)

        if not _coconut_match_check_14:  #393 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #393 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("typ" in _coconut_match_kwargs)):  #393 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], bool):  #393 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #393 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #393 (line in Coconut source)
                    _coconut_match_temp_87 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("typ")  #393 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_match_temp_87  #393 (line in Coconut source)
                    if not _coconut_match_kwargs:  #393 (line in Coconut source)
                        _coconut_match_check_14 = True  #393 (line in Coconut source)
            if _coconut_match_check_14:  #393 (line in Coconut source)
                x = _coconut_match_set_name_x  #393 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #393 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #393 (line in Coconut source)
                if origin in (int, float, complex):  #393 (line in Coconut source)

                    return _coconut_tail_call_of(_mismatch)(x, typ)  #393 (line in Coconut source)
                else:  #393 (line in Coconut source)
                    _coconut_match_check_14 = False  #393 (line in Coconut source)

        if not _coconut_match_check_14:  #394 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #394 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #394 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], int):  #394 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #394 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #394 (line in Coconut source)
                    if not _coconut_match_kwargs:  #394 (line in Coconut source)
                        _coconut_match_check_14 = True  #394 (line in Coconut source)
            if _coconut_match_check_14:  #394 (line in Coconut source)
                x = _coconut_match_set_name_x  #394 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #394 (line in Coconut source)
                if _is_kind(origin, (float, _Fraction)):  #394 (line in Coconut source)

                    return _coconut_tail_call_of(origin)(x)  #394 (line in Coconut source)
                else:  #394 (line in Coconut source)
                    _coconut_match_check_14 = False  #394 (line in Coconut source)

        if not _coconut_match_check_14:  #395 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #395 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #395 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (int, float)):  #395 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #395 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #395 (line in Coconut source)
                    if not _coconut_match_kwargs:  #395 (line in Coconut source)
                        _coconut_match_check_14 = True  #395 (line in Coconut source)
            if _coconut_match_check_14:  #395 (line in Coconut source)
                x = _coconut_match_set_name_x  #395 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #395 (line in Coconut source)
                if _is_kind(origin, complex):  #395 (line in Coconut source)

                    return _coconut_tail_call_of(complex)(x)  #395 (line in Coconut source)
                else:  #395 (line in Coconut source)
                    _coconut_match_check_14 = False  #395 (line in Coconut source)

        if not _coconut_match_check_14:  #396 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #396 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("typ" in _coconut_match_kwargs)):  #396 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], int):  #396 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #396 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #396 (line in Coconut source)
                    _coconut_match_temp_88 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("typ")  #396 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_match_temp_88  #396 (line in Coconut source)
                    if not _coconut_match_kwargs:  #396 (line in Coconut source)
                        _coconut_match_check_14 = True  #396 (line in Coconut source)
            if _coconut_match_check_14:  #396 (line in Coconut source)
                x = _coconut_match_set_name_x  #396 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #396 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #396 (line in Coconut source)
                if _is_kind(origin, int) and origin not in (int, bool):  #396 (line in Coconut source)

                    try:  #397 (line in Coconut source)
                        return origin(x)  #398 (line in Coconut source)
                    except (ArithmeticError, ValueError):  #399 (line in Coconut source)
                        _mismatch(x, typ)  #400 (line in Coconut source)

                else:  #396 (line in Coconut source)
                    _coconut_match_check_14 = False  #396 (line in Coconut source)

        if not _coconut_match_check_14:  #402 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #402 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs):  #402 (line in Coconut source)
                if ((isinstance)(_coconut_match_args[0], list)) and (_coconut_match_args[1] == tuple):  #402 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #402 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_args[2]  #402 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_89, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_89, _coconut.list) or _coconut.isinstance(_coconut_match_temp_89, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_89) == 2):  #402 (line in Coconut source)
                        _coconut_match_set_name_elem = _coconut_match_temp_89[0]  #402 (line in Coconut source)
                        if _coconut_match_temp_89[1] == ...:  #402 (line in Coconut source)
                            if not _coconut_match_kwargs:  #402 (line in Coconut source)
                                _coconut_match_check_14 = True  #402 (line in Coconut source)
            if _coconut_match_check_14:  #402 (line in Coconut source)
                x = _coconut_match_set_name_x  #402 (line in Coconut source)
                elem = _coconut_match_set_name_elem  #402 (line in Coconut source)
                if _coconut_match_check_14 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_89, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_89, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_89, _coconut.str_like_types)):  #402 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _convert_to:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #402 (line in Coconut source)

                return tuple((_convert(y, elem) for y in x))  #402 (line in Coconut source)

        if not _coconut_match_check_14:  #403 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #403 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("x" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("typ" in _coconut_match_kwargs)):  #403 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #403 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #403 (line in Coconut source)
                    _coconut_match_temp_90 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #403 (line in Coconut source)
                    _coconut_match_temp_91 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("typ")  #403 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_90  #403 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_match_temp_91  #403 (line in Coconut source)
                    if not _coconut_match_kwargs:  #403 (line in Coconut source)
                        _coconut_match_check_14 = True  #403 (line in Coconut source)
            if _coconut_match_check_14:  #403 (line in Coconut source)
                x = _coconut_match_set_name_x  #403 (line in Coconut source)
                args = _coconut_match_set_name_args  #403 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #403 (line in Coconut source)
                if type(x) is tuple and args and args[-1] is not ...:  #403 (line in Coconut source)

                    if len(x) == len(args):  #404 (line in Coconut source)
                        return tuple(map(_convert, x, args))  #404 (line in Coconut source)
                    return _coconut_tail_call_of(_mismatch)(x, typ)  #404 (line in Coconut source)
                else:  #403 (line in Coconut source)
                    _coconut_match_check_14 = False  #403 (line in Coconut source)

        if not _coconut_match_check_14:  #405 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #405 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #405 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], list):  #405 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #405 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #405 (line in Coconut source)
                    _coconut_match_temp_92 = _coconut_match_args[2]  #405 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_92, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_92, _coconut.list) or _coconut.isinstance(_coconut_match_temp_92, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_92) == 1):  #405 (line in Coconut source)
                        _coconut_match_set_name_elem = _coconut_match_temp_92[0]  #405 (line in Coconut source)
                        if not _coconut_match_kwargs:  #405 (line in Coconut source)
                            _coconut_match_check_14 = True  #405 (line in Coconut source)
            if _coconut_match_check_14:  #405 (line in Coconut source)
                x = _coconut_match_set_name_x  #405 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #405 (line in Coconut source)
                elem = _coconut_match_set_name_elem  #405 (line in Coconut source)
                if _is_kind(list, origin):  #405 (line in Coconut source)
                    if _coconut_match_check_14 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_92, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_92, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_92, _coconut.str_like_types)):  #405 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _convert_to:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #405 (line in Coconut source)

                    return [_convert(y, elem) for y in x]  #405 (line in Coconut source)

                else:  #405 (line in Coconut source)
                    _coconut_match_check_14 = False  #405 (line in Coconut source)

        if not _coconut_match_check_14:  #407 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #407 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #407 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (_ListedDict, _ListedSet)):  #407 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #407 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #407 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[2]  #407 (line in Coconut source)
                    if not _coconut_match_kwargs:  #407 (line in Coconut source)
                        _coconut_match_check_14 = True  #407 (line in Coconut source)
            if _coconut_match_check_14:  #407 (line in Coconut source)
                x = _coconut_match_set_name_x  #407 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #407 (line in Coconut source)
                args = _coconut_match_set_name_args  #407 (line in Coconut source)
                if _is_kind(origin, _Set):  #407 (line in Coconut source)

                    return _coconut_tail_call_of(((frozenset if origin is frozenset else ident)))(  #409 (line in Coconut source)
                        {_convert(y, elem) for y in x.listed for elem in args or (None,)})  #408 (line in Coconut source)
                else:  #407 (line in Coconut source)
                    _coconut_match_check_14 = False  #407 (line in Coconut source)

        if not _coconut_match_check_14:  #411 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #411 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #411 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], dict):  #411 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #411 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #411 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[2]  #411 (line in Coconut source)
                    if not _coconut_match_kwargs:  #411 (line in Coconut source)
                        _coconut_match_check_14 = True  #411 (line in Coconut source)
            if _coconut_match_check_14:  #411 (line in Coconut source)
                x = _coconut_match_set_name_x  #411 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #411 (line in Coconut source)
                args = _coconut_match_set_name_args  #411 (line in Coconut source)
                if _is_kind(origin, _Mapping):  #411 (line in Coconut source)

                    _coconut_where_key_0, _coconut_where_value_0 = args or (None, None)  #413 (line in Coconut source)
                    return _coconut_tail_call_of(((frozendict if origin is frozendict else ident)))({_convert(k, _coconut_where_key_0): _convert(v, _coconut_where_value_0) for k, v in x.items()})  #412 (line in Coconut source)

                else:  #411 (line in Coconut source)
                    _coconut_match_check_14 = False  #411 (line in Coconut source)

        if not _coconut_match_check_14:  #414 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #414 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #414 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #414 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #414 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[2]  #414 (line in Coconut source)
                if not _coconut_match_kwargs:  #414 (line in Coconut source)
                    _coconut_match_check_14 = True  #414 (line in Coconut source)
            if _coconut_match_check_14:  #414 (line in Coconut source)
                x = _coconut_match_set_name_x  #414 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #414 (line in Coconut source)
                args = _coconut_match_set_name_args  #414 (line in Coconut source)
                if (hasattr)(x, "_fields") and _is_kind(type(x), origin):  #414 (line in Coconut source)

                    return _coconut_tail_call_of(type(x))(*map(_convert, tuple.__iter__(x), _types_of_fields(type(x), args, origin)))  #415 (line in Coconut source)
                else:  #414 (line in Coconut source)
                    _coconut_match_check_14 = False  #414 (line in Coconut source)

        if not _coconut_match_check_14:  #416 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #416 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("typ" in _coconut_match_kwargs)):  #416 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #416 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("typ")  #416 (line in Coconut source)
                if (isinstance)(_coconut_match_args[1], type):  #416 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #416 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_match_temp_93  #416 (line in Coconut source)
                    if not _coconut_match_kwargs:  #416 (line in Coconut source)
                        _coconut_match_check_14 = True  #416 (line in Coconut source)
            if _coconut_match_check_14:  #416 (line in Coconut source)
                x = _coconut_match_set_name_x  #416 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #416 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #416 (line in Coconut source)
                if not getattr(origin, "_is_protocol", False):  #416 (line in Coconut source)

                    if (isinstance)(x, origin):  #417 (line in Coconut source)
                        return x  #417 (line in Coconut source)
                    return _coconut_tail_call_of(_mismatch)(x, typ)  #417 (line in Coconut source)

                else:  #416 (line in Coconut source)
                    _coconut_match_check_14 = False  #416 (line in Coconut source)

        if not _coconut_match_check_14:  #419 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #419 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs):  #419 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #419 (line in Coconut source)
                if not _coconut_match_kwargs:  #419 (line in Coconut source)
                    _coconut_match_check_14 = True  #419 (line in Coconut source)
            if _coconut_match_check_14:  #419 (line in Coconut source)
                x = _coconut_match_set_name_x  #419 (line in Coconut source)

                return _coconut_tail_call_of(_plain)(x)  #419 (line in Coconut source)



        if _coconut_match_check_14 is False:  #382 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _convert_to:', _coconut_match_args, _coconut_match_kwargs)  #382 (line in Coconut source)




def _convert_to_any(x: T.Any, types: T.Tuple[T.Any, ...], typ: T.Any) -> T.Any:  #422 (line in Coconut source)
    """What was read as x, as the type of a union that needs no conversion, or else as the first that fits."""  #423 (line in Coconut source)
    converted = [r.result for r in (safe_call(_convert, x, tp) for tp in types) if r]  #424 (line in Coconut source)
    if not converted:  #425 (line in Coconut source)
        _mismatch(x, typ)  #426 (line in Coconut source)
    return next((y for y in converted if type(y) is type(x) and y == x), converted[0])  #427 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_convert_to_any)  #422 (line in Coconut source)


def _types_of_fields(cls: T.Any, args: T.Tuple[T.Any, ...], owner: T.Any) -> T.Tuple[T.Any, ...]:  #430 (line in Coconut source)
    """The types of cls's fields, or None for each if its annotations can't be resolved (as for a local type)."""  #431 (line in Coconut source)
    types = safe_call(field_types, cls, args, owner).result_or(None)  #432 (line in Coconut source)
    return (None,) * len(cls._fields) if types is None else tuple(types.values())  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_types_of_fields)  #430 (line in Coconut source)


if TYPE_CHECKING:  #436 (line in Coconut source)
    @_coconut_tco  #436 (line in Coconut source)
    def _reads_as(typ: T.Any, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #436 (line in Coconut source)
        """reads, for a type that might have a Read instance: its own __readsPrec__(d, s)."""  #436 (line in Coconut source)

        _coconut_case_typ_4 = typ  #439 (line in Coconut source)
        if _coconut_case_typ_4 is not None and (defines)(unalias(_coconut_case_typ_4), "__readsPrec__"):  #440 (line in Coconut source)
            return method(unalias(_coconut_case_typ_4), "__readsPrec__")(0, s)  #441 (line in Coconut source)
        return _reads_prec(0, s)  #442 (line in Coconut source)


else:  #436 (line in Coconut source)
    @_coconut_tco  #436 (line in Coconut source)
    @_coconut_match_params('0 typ, s', {"typ": 'T.Any', "s": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #437 (line in Coconut source)
    def _reads_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #436 (line in Coconut source)
        """reads, for a type that might have a Read instance: its own __readsPrec__(d, s)."""  #436 (line in Coconut source)

        _coconut_match_check_15 = False  # type: _coconut.bool  #436 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #436 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #436 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #436 (line in Coconut source)
        if not _coconut_match_check_15:  #439 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #439 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("typ" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #439 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("typ")  #439 (line in Coconut source)
                _coconut_match_temp_95 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #439 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_match_temp_94  #439 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_95  #439 (line in Coconut source)
                if not _coconut_match_kwargs:  #439 (line in Coconut source)
                    _coconut_match_check_15 = True  #439 (line in Coconut source)
            if _coconut_match_check_15:  #439 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #439 (line in Coconut source)
                s = _coconut_match_set_name_s  #439 (line in Coconut source)
                if typ is not None and (defines)(unalias(typ), "__readsPrec__"):  #440 (line in Coconut source)

                    return _coconut_tail_call_of(method(unalias(typ), "__readsPrec__"))(0, s)  #441 (line in Coconut source)
                else:  #440 (line in Coconut source)
                    _coconut_match_check_15 = False  #439 (line in Coconut source)

        if not _coconut_match_check_15:  #442 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #442 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #442 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #442 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_96  #442 (line in Coconut source)
                if not _coconut_match_kwargs:  #442 (line in Coconut source)
                    _coconut_match_check_15 = True  #442 (line in Coconut source)
            if _coconut_match_check_15:  #442 (line in Coconut source)
                s = _coconut_match_set_name_s  #442 (line in Coconut source)

                return _coconut_tail_call_of(_reads_prec)(0, s)  #442 (line in Coconut source)



        if _coconut_match_check_15 is False:  #436 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _reads_as:', _coconut_match_args, _coconut_match_kwargs)  #436 (line in Coconut source)




if TYPE_CHECKING:  #445 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #445 (line in Coconut source)
    @_coconut.typing.overload  #445 (line in Coconut source)
    @_coconut_tco  #445 (line in Coconut source)
    def read(s: str) -> T.Any:  #445 (line in Coconut source)
        """
    read :: Read a => String -> a
    -- read(s) parses s as Haskell syntax (see Read); read(s, T) also
    --  checks that the result is a T, converting the numbers and containers
    --  in it if necessary (e.g. read("1", float) == 1.0, and read("Just [1]",
    --  Maybe[T.List[float]]) == Just([1.0])). A type can read itself, with a static
    --  method __readsPrec__(d, s) that's a ReadS.
    """  #445 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #445 (line in Coconut source)
    @_coconut.typing.overload  #445 (line in Coconut source)
    @_coconut_tco  #445 (line in Coconut source)
    def read(s: str, typ: TypeForm[_coconut_typevar_A_2]) -> _coconut_typevar_A_2:  #445 (line in Coconut source)
        """
    read :: Read a => String -> a
    -- read(s) parses s as Haskell syntax (see Read); read(s, T) also
    --  checks that the result is a T, converting the numbers and containers
    --  in it if necessary (e.g. read("1", float) == 1.0, and read("Just [1]",
    --  Maybe[T.List[float]]) == Just([1.0])). A type can read itself, with a static
    --  method __readsPrec__(d, s) that's a ReadS.
    """  #445 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #445 (line in Coconut source)
    @_coconut_tco  #445 (line in Coconut source)
    def read(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #445 (line in Coconut source)
        """
    read :: Read a => String -> a
    -- read(s) parses s as Haskell syntax (see Read); read(s, T) also
    --  checks that the result is a T, converting the numbers and containers
    --  in it if necessary (e.g. read("1", float) == 1.0, and read("Just [1]",
    --  Maybe[T.List[float]]) == Just([1.0])). A type can read itself, with a static
    --  method __readsPrec__(d, s) that's a ReadS.
    """  #445 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #445 (line in Coconut source)
else:  #445 (line in Coconut source)
    @_coconut_tco  #445 (line in Coconut source)
    @_coconut_match_params('0 s, typ=None')  #453 (line in Coconut source)
    def read(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #445 (line in Coconut source)
        """
    read :: Read a => String -> a
    -- read(s) parses s as Haskell syntax (see Read); read(s, T) also
    --  checks that the result is a T, converting the numbers and containers
    --  in it if necessary (e.g. read("1", float) == 1.0, and read("Just [1]",
    --  Maybe[T.List[float]]) == Just([1.0])). A type can read itself, with a static
    --  method __readsPrec__(d, s) that's a ReadS.
    """  #445 (line in Coconut source)

        _coconut_match_check_16 = False  # type: _coconut.bool  #445 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #445 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #445 (line in Coconut source)
        if not _coconut_match_check_16:  #456 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "typ" in _coconut_match_kwargs)):  #456 (line in Coconut source)
                _coconut_match_temp_97 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #456 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ") if "typ" in _coconut_match_kwargs else _coconut_sentinel  #456 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_97  #456 (line in Coconut source)
                if _coconut_match_temp_98 is _coconut_sentinel:  #456 (line in Coconut source)
                    _coconut_match_temp_98 = None  #456 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_match_temp_98  #456 (line in Coconut source)
                if not _coconut_match_kwargs:  #456 (line in Coconut source)
                    _coconut_match_check_16 = True  #456 (line in Coconut source)
            if _coconut_match_check_16:  #456 (line in Coconut source)
                s = _coconut_match_set_name_s  #456 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #456 (line in Coconut source)

                _coconut_case_match_to_0 = [x for x, t in _reads_as(typ, s) if lex(t) == [("", ""),]]  #457 (line in Coconut source)
                _coconut_case_match_check_0 = False  # type: _coconut.bool  #458 (line in Coconut source)
                if TYPE_CHECKING:  #458 (line in Coconut source)
                    _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #458 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #458 (line in Coconut source)
                    x = _coconut_sentinel  #458 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #458 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_case_match_to_0[0]  #458 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #458 (line in Coconut source)
                if _coconut_case_match_check_0:  #458 (line in Coconut source)
                    x = _coconut_match_set_name_x  #458 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #458 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [x]:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #458 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #458 (line in Coconut source)
                    return _coconut_tail_call_of(_convert)(x, typ)  #459 (line in Coconut source)
                if _coconut_case_match_check_0 is False:  #460 (line in Coconut source)
                    if TYPE_CHECKING:  #460 (line in Coconut source)
                        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #460 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #460 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #460 (line in Coconut source)
                    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #460 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case []:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #460 (line in Coconut source)
                    if _coconut_case_match_check_0 is True:  #460 (line in Coconut source)
                        raise ValueError("Prelude.read: no parse")  #461 (line in Coconut source)
                if _coconut_case_match_check_0 is False:  #462 (line in Coconut source)
                    if TYPE_CHECKING:  #462 (line in Coconut source)
                        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #462 (line in Coconut source)
                    several = _coconut_case_match_to_0  #462 (line in Coconut source)
                    return _coconut_tail_call_of(_only)([r.result for r in (safe_call(_convert, x, typ) for x in several) if r])  #463 (line in Coconut source)



        if _coconut_match_check_16 is False:  #445 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def read[A]:', _coconut_match_args, _coconut_match_kwargs)  #445 (line in Coconut source)




def _only(xs: T.List[T.Any]) -> T.Any:  #466 (line in Coconut source)
    """The one of several parses that's of the type that was asked for."""  #467 (line in Coconut source)
    if len(xs) != 1:  #468 (line in Coconut source)
        raise ValueError("Prelude.read: ambiguous parse")  #469 (line in Coconut source)
    return xs[0]  #470 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_only)  #466 (line in Coconut source)


__all__ = [  #473 (line in Coconut source)
    "Read",  #474 (line in Coconut source)
    "ReadS",  #475 (line in Coconut source)
    "lexDigits",  #476 (line in Coconut source)
    "readLitChar",  #477 (line in Coconut source)
    "lexLitChar",  #478 (line in Coconut source)
    "lex",  #479 (line in Coconut source)
    "readsPrec",  #480 (line in Coconut source)
    "reads",  #481 (line in Coconut source)
    "readParen",  #482 (line in Coconut source)
    "readList",  #483 (line in Coconut source)
    "read"]  #484 (line in Coconut source)
