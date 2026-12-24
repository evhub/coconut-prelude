#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4c129d56

# Compiled with Coconut version 3.4.0-post_dev38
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
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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
            signed = (  #53 (line in Coconut source)
                [(s[:2] + ds, u) for ds, u in lexDigits(s[2:])]  #54 (line in Coconut source)
                if s[1:2] in ("+", "-")  #55 (line in Coconut source)
                else [])  #56 (line in Coconut source)
            unsigned = [(s[0] + ds, u) for ds, u in lexDigits(s[1:])]  #58 (line in Coconut source)
            return (signed + unsigned) or [("", s),]  #59 (line in Coconut source)
        return [("", s),]  #60 (line in Coconut source)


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

                    signed = (  #53 (line in Coconut source)
                        [(s[:2] + ds, u) for ds, u in lexDigits(s[2:])]  #54 (line in Coconut source)
                        if s[1:2] in ("+", "-")  #55 (line in Coconut source)
                        else [])  #56 (line in Coconut source)
                    unsigned = [(s[0] + ds, u) for ds, u in lexDigits(s[1:])]  #58 (line in Coconut source)
                    return (signed + unsigned) or [("", s),]  #59 (line in Coconut source)
                else:  #52 (line in Coconut source)
                    _coconut_match_check_0 = False  #52 (line in Coconut source)

        if not _coconut_match_check_0:  #60 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #60 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #60 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #60 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_1  #60 (line in Coconut source)
                if not _coconut_match_kwargs:  #60 (line in Coconut source)
                    _coconut_match_check_0 = True  #60 (line in Coconut source)
            if _coconut_match_check_0:  #60 (line in Coconut source)
                s = _coconut_match_set_name_s  #60 (line in Coconut source)

                return [("", s),]  #60 (line in Coconut source)



        if _coconut_match_check_0 is False:  #50 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _lex_exp:', _coconut_match_args, _coconut_match_kwargs)  #50 (line in Coconut source)




if TYPE_CHECKING:  #63 (line in Coconut source)
    @_coconut_tco  #63 (line in Coconut source)
    def _lex_frac_exp(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #63 (line in Coconut source)

        _coconut_case_item_0 = s  #65 (line in Coconut source)
        if _coconut.bool():  #65 (line in Coconut source)
            frac = _coconut_sentinel  #65 (line in Coconut source)
            if frac[:1].isdigit():  #65 (line in Coconut source)
                return [("." + ds + e, u) for ds, t in lexDigits(frac) for e, u in _lex_exp(t)]  #66 (line in Coconut source)
        return _lex_exp(s)  #68 (line in Coconut source)


else:  #63 (line in Coconut source)
    @_coconut_tco  #63 (line in Coconut source)
    @_coconut_match_params('0 s', {"s": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'})  #64 (line in Coconut source)
    def _lex_frac_exp(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #63 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #63 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #63 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #63 (line in Coconut source)
        if not _coconut_match_check_1:  #65 (line in Coconut source)
            if _coconut_match_args_len == 1:  #65 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith(".")):  #65 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0][1:]  #65 (line in Coconut source)
                    _coconut_match_set_name_frac = _coconut_match_temp_2  #65 (line in Coconut source)
                    if not _coconut_match_kwargs:  #65 (line in Coconut source)
                        _coconut_match_check_1 = True  #65 (line in Coconut source)
            if _coconut_match_check_1:  #65 (line in Coconut source)
                frac = _coconut_match_set_name_frac  #65 (line in Coconut source)
                if frac[:1].isdigit():  #65 (line in Coconut source)

                    return [("." + ds + e, u) for ds, t in lexDigits(frac) for e, u in _lex_exp(t)]  #66 (line in Coconut source)
                else:  #65 (line in Coconut source)
                    _coconut_match_check_1 = False  #65 (line in Coconut source)

        if not _coconut_match_check_1:  #68 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #68 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #68 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_3  #68 (line in Coconut source)
                if not _coconut_match_kwargs:  #68 (line in Coconut source)
                    _coconut_match_check_1 = True  #68 (line in Coconut source)
            if _coconut_match_check_1:  #68 (line in Coconut source)
                s = _coconut_match_set_name_s  #68 (line in Coconut source)

                return _coconut_tail_call_of(_lex_exp)(s)  #68 (line in Coconut source)



        if _coconut_match_check_1 is False:  #63 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _lex_frac_exp:', _coconut_match_args, _coconut_match_kwargs)  #63 (line in Coconut source)




_ascii_names: T.Tuple[str, ...] = (  #71 (line in Coconut source)
    "NUL", "SOH", "STX", "ETX", "EOT", "ENQ", "ACK", "BEL", "BS", "HT", "LF", "VT",  #72 (line in Coconut source)
    "FF", "CR", "SO", "SI", "DLE", "DC1", "DC2", "DC3", "DC4", "NAK", "SYN", "ETB",  #73 (line in Coconut source)
    "CAN", "EM", "SUB", "ESC", "FS", "GS", "RS", "US", "SP")  #74 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #71 (line in Coconut source)

#: the characters with ASCII control names (and SP and DEL)
_ascii_codes: T.Dict[str, str] = {  #78 (line in Coconut source)
    **{name: chr(i) for i, name in enumerate(_ascii_names)}, "DEL": "\x7f"}  #79 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)

#: longest first, so that SOH isn't read as SO followed by H
_ascii_by_length: T.List[str] = sorted(_ascii_codes, key=len, reverse=True)  #83 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #83 (line in Coconut source)

_simple_escapes: T.Dict[str, str] = {  #85 (line in Coconut source)
    "a": "\a",  #86 (line in Coconut source)
    "b": "\b",  #87 (line in Coconut source)
    "f": "\f",  #88 (line in Coconut source)
    "n": "\n",  #89 (line in Coconut source)
    "r": "\r",  #90 (line in Coconut source)
    "t": "\t",  #91 (line in Coconut source)
    "v": "\v",  #92 (line in Coconut source)
    "\\": "\\",  #93 (line in Coconut source)
    '"': '"',  #94 (line in Coconut source)
    "'": "'"}  #95 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #85 (line in Coconut source)


def _char_in_base(base: int, digits: str, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #99 (line in Coconut source)
    _coconut_where_ds_1, _coconut_where_rest_1 = _span(lambda c: c in digits, s)  #101 (line in Coconut source)


    return [(chr(int(_coconut_where_ds_1, base)), _coconut_where_rest_1),] if _coconut_where_ds_1 else []  #100 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_char_in_base)  #99 (line in Coconut source)


if TYPE_CHECKING:  #104 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    def readLitChar(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #104 (line in Coconut source)
        """
    import Data.Char
    readLitChar :: ReadS Char
    -- reads one (possibly escaped) character, as it would appear in a
    --  Haskell character or string literal
    """  #104 (line in Coconut source)

        if s == "":  #112 (line in Coconut source)
            return []  #112 (line in Coconut source)
        _coconut_case_item_1 = s  #113 (line in Coconut source)
        if _coconut.bool():  #114 (line in Coconut source)
            _coconut_case_esc_0 = _coconut_sentinel  #113 (line in Coconut source)
            if _coconut_case_esc_0[:1] in _simple_escapes and _coconut_case_esc_0[:1]:  #114 (line in Coconut source)
                return [(_simple_escapes[_coconut_case_esc_0[0]], _coconut_case_esc_0[1:]),]  #114 (line in Coconut source)
        _coconut_case_item_2 = s  #116 (line in Coconut source)
        if _coconut.bool():  #117 (line in Coconut source)
            _coconut_case_esc_1 = _coconut_sentinel  #116 (line in Coconut source)
            if _coconut_case_esc_1[:1] and "@" <= _coconut_case_esc_1[0] <= "_":  #117 (line in Coconut source)
                return [(chr(ord(_coconut_case_esc_1[0]) - 64), _coconut_case_esc_1[1:]),]  #118 (line in Coconut source)
        _coconut_case_item_3 = s  #119 (line in Coconut source)
        if _coconut.bool():  #119 (line in Coconut source)
            _coconut_case_esc_2 = _coconut_sentinel  #119 (line in Coconut source)
            if _coconut_case_esc_2[:1].isdigit():  #119 (line in Coconut source)
                return _char_in_base(10, "0123456789", _coconut_case_esc_2)  #119 (line in Coconut source)
        _coconut_case_item_4 = s  #120 (line in Coconut source)
        if _coconut.bool():  #120 (line in Coconut source)
            _coconut_case_esc_3 = _coconut_sentinel  #120 (line in Coconut source)
            return _char_in_base(16, "0123456789abcdefABCDEF", _coconut_case_esc_3)  #120 (line in Coconut source)
        _coconut_case_item_5 = s  #121 (line in Coconut source)
        if _coconut.bool():  #121 (line in Coconut source)
            _coconut_case_esc_4 = _coconut_sentinel  #121 (line in Coconut source)
            return _char_in_base(8, "01234567", _coconut_case_esc_4)  #121 (line in Coconut source)
        _coconut_case_item_6 = s  #122 (line in Coconut source)
        if _coconut.bool():  #122 (line in Coconut source)
            _coconut_case_esc_5 = _coconut_sentinel  #122 (line in Coconut source)
            return [(_ascii_codes[name], _coconut_case_esc_5[len(name):]) for name in _ascii_by_length if _coconut_case_esc_5.startswith(name)][  #122 (line in Coconut source)
                :1]  #123 (line in Coconut source)
        return [(s[0], s[1:]),]  #125 (line in Coconut source)


else:  #104 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    @_coconut_match_params('0 s', {"s": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'})  #110 (line in Coconut source)
    def readLitChar(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #104 (line in Coconut source)
        """
    import Data.Char
    readLitChar :: ReadS Char
    -- reads one (possibly escaped) character, as it would appear in a
    --  Haskell character or string literal
    """  #104 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #104 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #104 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #104 (line in Coconut source)
        if not _coconut_match_check_2:  #112 (line in Coconut source)
            if _coconut_match_args_len == 1:  #112 (line in Coconut source)
                if _coconut_match_args[0] == "":  #112 (line in Coconut source)
                    if not _coconut_match_kwargs:  #112 (line in Coconut source)
                        _coconut_match_check_2 = True  #112 (line in Coconut source)
            if _coconut_match_check_2:  #112 (line in Coconut source)

                return []  #112 (line in Coconut source)

        if not _coconut_match_check_2:  #113 (line in Coconut source)
            if _coconut_match_args_len == 1:  #113 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("\\")):  #113 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0][1:]  #113 (line in Coconut source)
                    _coconut_match_set_name_esc = _coconut_match_temp_4  #113 (line in Coconut source)
                    if not _coconut_match_kwargs:  #113 (line in Coconut source)
                        _coconut_match_check_2 = True  #113 (line in Coconut source)
            if _coconut_match_check_2:  #113 (line in Coconut source)
                esc = _coconut_match_set_name_esc  #113 (line in Coconut source)
                if esc[:1] in _simple_escapes and esc[:1]:  #114 (line in Coconut source)

                    return [(_simple_escapes[esc[0]], esc[1:]),]  #115 (line in Coconut source)
                else:  #114 (line in Coconut source)
                    _coconut_match_check_2 = False  #113 (line in Coconut source)

        if not _coconut_match_check_2:  #116 (line in Coconut source)
            if _coconut_match_args_len == 1:  #116 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 2) and (_coconut_match_args[0].startswith("\\^")):  #116 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0][2:]  #116 (line in Coconut source)
                    _coconut_match_set_name_esc = _coconut_match_temp_5  #116 (line in Coconut source)
                    if not _coconut_match_kwargs:  #116 (line in Coconut source)
                        _coconut_match_check_2 = True  #116 (line in Coconut source)
            if _coconut_match_check_2:  #116 (line in Coconut source)
                esc = _coconut_match_set_name_esc  #116 (line in Coconut source)
                if esc[:1] and "@" <= esc[0] <= "_":  #117 (line in Coconut source)

                    return [(chr(ord(esc[0]) - 64), esc[1:]),]  #118 (line in Coconut source)
                else:  #117 (line in Coconut source)
                    _coconut_match_check_2 = False  #116 (line in Coconut source)

        if not _coconut_match_check_2:  #119 (line in Coconut source)
            if _coconut_match_args_len == 1:  #119 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("\\")):  #119 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0][1:]  #119 (line in Coconut source)
                    _coconut_match_set_name_esc = _coconut_match_temp_6  #119 (line in Coconut source)
                    if not _coconut_match_kwargs:  #119 (line in Coconut source)
                        _coconut_match_check_2 = True  #119 (line in Coconut source)
            if _coconut_match_check_2:  #119 (line in Coconut source)
                esc = _coconut_match_set_name_esc  #119 (line in Coconut source)
                if esc[:1].isdigit():  #119 (line in Coconut source)

                    return _coconut_tail_call_of(_char_in_base)(10, "0123456789", esc)  #119 (line in Coconut source)
                else:  #119 (line in Coconut source)
                    _coconut_match_check_2 = False  #119 (line in Coconut source)

        if not _coconut_match_check_2:  #120 (line in Coconut source)
            if _coconut_match_args_len == 1:  #120 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 2) and (_coconut_match_args[0].startswith("\\x")):  #120 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0][2:]  #120 (line in Coconut source)
                    _coconut_match_set_name_esc = _coconut_match_temp_7  #120 (line in Coconut source)
                    if not _coconut_match_kwargs:  #120 (line in Coconut source)
                        _coconut_match_check_2 = True  #120 (line in Coconut source)
            if _coconut_match_check_2:  #120 (line in Coconut source)
                esc = _coconut_match_set_name_esc  #120 (line in Coconut source)

                return _coconut_tail_call_of(_char_in_base)(16, "0123456789abcdefABCDEF", esc)  #120 (line in Coconut source)

        if not _coconut_match_check_2:  #121 (line in Coconut source)
            if _coconut_match_args_len == 1:  #121 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 2) and (_coconut_match_args[0].startswith("\\o")):  #121 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0][2:]  #121 (line in Coconut source)
                    _coconut_match_set_name_esc = _coconut_match_temp_8  #121 (line in Coconut source)
                    if not _coconut_match_kwargs:  #121 (line in Coconut source)
                        _coconut_match_check_2 = True  #121 (line in Coconut source)
            if _coconut_match_check_2:  #121 (line in Coconut source)
                esc = _coconut_match_set_name_esc  #121 (line in Coconut source)

                return _coconut_tail_call_of(_char_in_base)(8, "01234567", esc)  #121 (line in Coconut source)

        if not _coconut_match_check_2:  #122 (line in Coconut source)
            if _coconut_match_args_len == 1:  #122 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("\\")):  #122 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0][1:]  #122 (line in Coconut source)
                    _coconut_match_set_name_esc = _coconut_match_temp_9  #122 (line in Coconut source)
                    if not _coconut_match_kwargs:  #122 (line in Coconut source)
                        _coconut_match_check_2 = True  #122 (line in Coconut source)
            if _coconut_match_check_2:  #122 (line in Coconut source)
                esc = _coconut_match_set_name_esc  #122 (line in Coconut source)

                return [(_ascii_codes[name], esc[len(name):]) for name in _ascii_by_length if esc.startswith(name)][  #122 (line in Coconut source)
                    :1]  #123 (line in Coconut source)

        if not _coconut_match_check_2:  #125 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #125 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #125 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_10  #125 (line in Coconut source)
                if not _coconut_match_kwargs:  #125 (line in Coconut source)
                    _coconut_match_check_2 = True  #125 (line in Coconut source)
            if _coconut_match_check_2:  #125 (line in Coconut source)
                s = _coconut_match_set_name_s  #125 (line in Coconut source)

                return [(s[0], s[1:]),]  #125 (line in Coconut source)



        if _coconut_match_check_2 is False:  #104 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def readLitChar:', _coconut_match_args, _coconut_match_kwargs)  #104 (line in Coconut source)




def lexLitChar(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #128 (line in Coconut source)
    """
    import Data.Char
    lexLitChar :: ReadS String
    -- like readLitChar, but returns the unprocessed text of the character
    """  #133 (line in Coconut source)
    return [(s[:len(s) - len(rest)], rest) for _, rest in readLitChar(s)]  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lexLitChar)  #128 (line in Coconut source)


if TYPE_CHECKING:  #137 (line in Coconut source)
    @_coconut_tco  #137 (line in Coconut source)
    def _read_string_body(acc: T.Tuple[str, ...], rest: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #137 (line in Coconut source)
        """Read the rest of a string literal after its opening quote, after the characters in acc."""  #137 (line in Coconut source)

        if rest == "":  #140 (line in Coconut source)
            return []  #140 (line in Coconut source)
        _coconut_case_item_7 = rest  #141 (line in Coconut source)
        if _coconut.bool():  #141 (line in Coconut source)
            _coconut_case_rest_0 = _coconut_sentinel  #141 (line in Coconut source)
            return [("".join(acc), _coconut_case_rest_0),]  #141 (line in Coconut source)
        _coconut_case_item_8 = rest  #142 (line in Coconut source)
        if _coconut.bool():  #142 (line in Coconut source)
            _coconut_case_rest_1 = _coconut_sentinel  #142 (line in Coconut source)
            return _read_string_body(acc, _coconut_case_rest_1)  #142 (line in Coconut source)
# a string gap: backslash, whitespace, backslash
        _coconut_case_item_9 = rest  #144 (line in Coconut source)
        if _coconut.bool():  #144 (line in Coconut source)
            gap = _coconut_sentinel  #144 (line in Coconut source)
            if gap[:1].isspace():  #144 (line in Coconut source)
                gap_end = gap.find("\\")  #145 (line in Coconut source)
                return _read_string_body(acc, gap[gap_end + 1:]) if gap_end >= 0 else []  #146 (line in Coconut source)
        if readLitChar(rest):  #147 (line in Coconut source)
            [(c, after)] = readLitChar(rest)  #148 (line in Coconut source)
            return _read_string_body(acc + (c,), after)  #149 (line in Coconut source)
        return []  #150 (line in Coconut source)


#: the digits of each base that a number literal can be written in
else:  #137 (line in Coconut source)
    @_coconut_tco  #137 (line in Coconut source)
    @_coconut_match_params('0 acc, rest', {"acc": 'T.Tuple[str, ...]', "rest": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'})  #138 (line in Coconut source)
    def _read_string_body(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #137 (line in Coconut source)
        """Read the rest of a string literal after its opening quote, after the characters in acc."""  #137 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #137 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #137 (line in Coconut source)
        while True:  #137 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #137 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #137 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #137 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #137 (line in Coconut source)
            if not _coconut_match_check_3:  #140 (line in Coconut source)
                if _coconut_match_args_len == 2:  #140 (line in Coconut source)
                    if _coconut_match_args[1] == "":  #140 (line in Coconut source)
                        if not _coconut_match_kwargs:  #140 (line in Coconut source)
                            _coconut_match_check_3 = True  #140 (line in Coconut source)
                if _coconut_match_check_3:  #140 (line in Coconut source)

                    return []  #140 (line in Coconut source)

            if not _coconut_match_check_3:  #141 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs):  #141 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith('"')):  #141 (line in Coconut source)
                        _coconut_match_set_name_acc = _coconut_match_args[0]  #141 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_args[1][1:]  #141 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_11  #141 (line in Coconut source)
                        if not _coconut_match_kwargs:  #141 (line in Coconut source)
                            _coconut_match_check_3 = True  #141 (line in Coconut source)
                if _coconut_match_check_3:  #141 (line in Coconut source)
                    acc = _coconut_match_set_name_acc  #141 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #141 (line in Coconut source)

                    return [("".join(acc), rest),]  #141 (line in Coconut source)

            if not _coconut_match_check_3:  #142 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs):  #142 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 2) and (_coconut_match_args[1].startswith("\\&")):  #142 (line in Coconut source)
                        _coconut_match_set_name_acc = _coconut_match_args[0]  #142 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_args[1][2:]  #142 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_12  #142 (line in Coconut source)
                        if not _coconut_match_kwargs:  #142 (line in Coconut source)
                            _coconut_match_check_3 = True  #142 (line in Coconut source)
                if _coconut_match_check_3:  #142 (line in Coconut source)
                    acc = _coconut_match_set_name_acc  #142 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #142 (line in Coconut source)

                    try:  #142 (line in Coconut source)
                        _coconut_tre_check_0 = _read_string_body is _coconut_recursive_func_0  #142 (line in Coconut source)
                    except _coconut.NameError:  #142 (line in Coconut source)
                        _coconut_tre_check_0 = False  #142 (line in Coconut source)
                    if _coconut_tre_check_0:  #142 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(acc, rest)  #142 (line in Coconut source)
                        continue  #142 (line in Coconut source)
                    else:  #142 (line in Coconut source)
                        return _coconut_tail_call_of(_read_string_body)(acc, rest)  #142 (line in Coconut source)



            if not _coconut_match_check_3:  #144 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs):  #144 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith("\\")):  #144 (line in Coconut source)
                        _coconut_match_set_name_acc = _coconut_match_args[0]  #144 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_args[1][1:]  #144 (line in Coconut source)
                        _coconut_match_set_name_gap = _coconut_match_temp_13  #144 (line in Coconut source)
                        if not _coconut_match_kwargs:  #144 (line in Coconut source)
                            _coconut_match_check_3 = True  #144 (line in Coconut source)
                if _coconut_match_check_3:  #144 (line in Coconut source)
                    acc = _coconut_match_set_name_acc  #144 (line in Coconut source)
                    gap = _coconut_match_set_name_gap  #144 (line in Coconut source)
                    if gap[:1].isspace():  #144 (line in Coconut source)

                        gap_end = gap.find("\\")  #145 (line in Coconut source)
                        if gap_end >= 0:  #146 (line in Coconut source)
                            try:  #146 (line in Coconut source)
                                _coconut_tre_check_0 = _read_string_body is _coconut_recursive_func_0  #146 (line in Coconut source)
                            except _coconut.NameError:  #146 (line in Coconut source)
                                _coconut_tre_check_0 = False  #146 (line in Coconut source)
                            if _coconut_tre_check_0:  #146 (line in Coconut source)
                                (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(acc, gap[gap_end + 1:])  #146 (line in Coconut source)
                                continue  #146 (line in Coconut source)
                            else:  #146 (line in Coconut source)
                                return _coconut_tail_call_of(_read_string_body)(acc, gap[gap_end + 1:])  #146 (line in Coconut source)
                        return []  #146 (line in Coconut source)
                    else:  #144 (line in Coconut source)
                        _coconut_match_check_3 = False  #144 (line in Coconut source)

            if not _coconut_match_check_3:  #147 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #147 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("rest" in _coconut_match_kwargs)):  #147 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("acc")  #147 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rest")  #147 (line in Coconut source)
                    _coconut_match_set_name_acc = _coconut_match_temp_14  #147 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_15  #147 (line in Coconut source)
                    if not _coconut_match_kwargs:  #147 (line in Coconut source)
                        _coconut_match_check_3 = True  #147 (line in Coconut source)
                if _coconut_match_check_3:  #147 (line in Coconut source)
                    acc = _coconut_match_set_name_acc  #147 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #147 (line in Coconut source)
                    if readLitChar(rest):  #147 (line in Coconut source)

                        [(c, after)] = readLitChar(rest)  #148 (line in Coconut source)
                        try:  #149 (line in Coconut source)
                            _coconut_tre_check_0 = _read_string_body is _coconut_recursive_func_0  #149 (line in Coconut source)
                        except _coconut.NameError:  #149 (line in Coconut source)
                            _coconut_tre_check_0 = False  #149 (line in Coconut source)
                        if _coconut_tre_check_0:  #149 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(acc + (c,), after)  #149 (line in Coconut source)
                            continue  #149 (line in Coconut source)
                        else:  #149 (line in Coconut source)
                            return _coconut_tail_call_of(_read_string_body)(acc + (c,), after)  #149 (line in Coconut source)

                    else:  #147 (line in Coconut source)
                        _coconut_match_check_3 = False  #147 (line in Coconut source)

            if not _coconut_match_check_3:  #150 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #150 (line in Coconut source)
                if _coconut_match_args_len == 2:  #150 (line in Coconut source)
                    if not _coconut_match_kwargs:  #150 (line in Coconut source)
                        _coconut_match_check_3 = True  #150 (line in Coconut source)
                if _coconut_match_check_3:  #150 (line in Coconut source)

                    return []  #150 (line in Coconut source)




            if _coconut_match_check_3 is False:  #137 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _read_string_body:', _coconut_match_args, _coconut_match_kwargs)  #137 (line in Coconut source)
            return None  #137 (line in Coconut source)

    _coconut_recursive_func_0 = _read_string_body  #137 (line in Coconut source)



_base_digits: T.Dict[str, str] = {  #154 (line in Coconut source)
    "x": "0123456789abcdefABCDEF", "o": "01234567", "b": "01"}  #155 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #154 (line in Coconut source)


if TYPE_CHECKING:  #159 (line in Coconut source)
    @_coconut_tco  #159 (line in Coconut source)
    def lex(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #159 (line in Coconut source)
        """
    lex :: ReadS String
    -- lex reads a single Haskell token from the beginning of a string,
    --  skipping leading whitespace, as in the Haskell Report
    """  #159 (line in Coconut source)

        if s[:1].isspace():  #166 (line in Coconut source)
            return lex(s.lstrip())  #166 (line in Coconut source)
        if s == "":  #167 (line in Coconut source)
            return [("", ""),]  #167 (line in Coconut source)
        _coconut_case_item_10 = s  #168 (line in Coconut source)
        if _coconut.bool():  #169 (line in Coconut source)
            _coconut_case_rest_2 = _coconut_sentinel  #168 (line in Coconut source)
            return [("'" + ch + "'", t[1:])  #169 (line in Coconut source)
                for ch, t in lexLitChar(_coconut_case_rest_2)  #170 (line in Coconut source)
                if ch != "'" and t[:1] == "'"]  #171 (line in Coconut source)
        _coconut_case_item_11 = s  #173 (line in Coconut source)
        if _coconut.bool():  #174 (line in Coconut source)
            _coconut_case_rest_3 = _coconut_sentinel  #173 (line in Coconut source)
            return [('"' + _coconut_case_rest_3[:len(_coconut_case_rest_3) - len(t)], t) for _, t in _read_string_body((), _coconut_case_rest_3)]  #174 (line in Coconut source)
        if s[0] in _single_chars:  #176 (line in Coconut source)
            return [(s[0], s[1:]),]  #176 (line in Coconut source)
        if s[0] in _symbol_chars:  #177 (line in Coconut source)
            return [_span(lambda x: x in _symbol_chars, s),]  #177 (line in Coconut source)
        if s[0].isalpha():  #178 (line in Coconut source)
            return [_span(_is_id_char, s),]  #178 (line in Coconut source)
        _coconut_case_item_12 = s  #179 (line in Coconut source)
        if _coconut.bool():  #181 (line in Coconut source)
            based = _coconut_sentinel  #179 (line in Coconut source)
            if based[:1].lower() in _base_digits and based[1:2] and based[1] in _base_digits[based[0].lower()]:  #181 (line in Coconut source)
                _coconut_where_ds_2, _coconut_where_rest_2 = _span(lambda x: x in _base_digits[based[0].lower()], based[1:])  #186 (line in Coconut source)
                return [("0" + based[0] + _coconut_where_ds_2, _coconut_where_rest_2),]  #185 (line in Coconut source)

        if s[0].isdigit():  #187 (line in Coconut source)
            _coconut_where_ds_3, _coconut_where_t_0 = _span(((lambda _coconut_obj: _coconut_obj.isdigit()) if TYPE_CHECKING else _coconut.operator.methodcaller("isdigit")), s)  #189 (line in Coconut source)
            return [(_coconut_where_ds_3 + fe, u) for fe, u in _lex_frac_exp(_coconut_where_t_0)]  #188 (line in Coconut source)

        return []  #190 (line in Coconut source)


# Parsing:


else:  #159 (line in Coconut source)
    @_coconut_tco  #159 (line in Coconut source)
    @_coconut_match_params('0 s', {"s": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'})  #164 (line in Coconut source)
    def lex(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #159 (line in Coconut source)
        """
    lex :: ReadS String
    -- lex reads a single Haskell token from the beginning of a string,
    --  skipping leading whitespace, as in the Haskell Report
    """  #159 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #159 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #159 (line in Coconut source)
        while True:  #159 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #159 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #159 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #159 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #159 (line in Coconut source)
            if not _coconut_match_check_4:  #166 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #166 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #166 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #166 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_16  #166 (line in Coconut source)
                    if not _coconut_match_kwargs:  #166 (line in Coconut source)
                        _coconut_match_check_4 = True  #166 (line in Coconut source)
                if _coconut_match_check_4:  #166 (line in Coconut source)
                    s = _coconut_match_set_name_s  #166 (line in Coconut source)
                    if s[:1].isspace():  #166 (line in Coconut source)

                        try:  #166 (line in Coconut source)
                            _coconut_tre_check_0 = lex is _coconut_recursive_func_1  #166 (line in Coconut source)
                        except _coconut.NameError:  #166 (line in Coconut source)
                            _coconut_tre_check_0 = False  #166 (line in Coconut source)
                        if _coconut_tre_check_0:  #166 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(s.lstrip())  #166 (line in Coconut source)
                            continue  #166 (line in Coconut source)
                        else:  #166 (line in Coconut source)
                            return _coconut_tail_call_of(lex)(s.lstrip())  #166 (line in Coconut source)

                    else:  #166 (line in Coconut source)
                        _coconut_match_check_4 = False  #166 (line in Coconut source)

            if not _coconut_match_check_4:  #167 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #167 (line in Coconut source)
                if _coconut_match_args_len == 1:  #167 (line in Coconut source)
                    if _coconut_match_args[0] == "":  #167 (line in Coconut source)
                        if not _coconut_match_kwargs:  #167 (line in Coconut source)
                            _coconut_match_check_4 = True  #167 (line in Coconut source)
                if _coconut_match_check_4:  #167 (line in Coconut source)

                    return [("", ""),]  #167 (line in Coconut source)

            if not _coconut_match_check_4:  #168 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #168 (line in Coconut source)
                if _coconut_match_args_len == 1:  #168 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("'")):  #168 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_args[0][1:]  #168 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_17  #168 (line in Coconut source)
                        if not _coconut_match_kwargs:  #168 (line in Coconut source)
                            _coconut_match_check_4 = True  #168 (line in Coconut source)
                if _coconut_match_check_4:  #168 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #168 (line in Coconut source)

                    return [("'" + ch + "'", t[1:])  #169 (line in Coconut source)
                        for ch, t in lexLitChar(rest)  #170 (line in Coconut source)
                        if ch != "'" and t[:1] == "'"]  #171 (line in Coconut source)

            if not _coconut_match_check_4:  #173 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #173 (line in Coconut source)
                if _coconut_match_args_len == 1:  #173 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith('"')):  #173 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_args[0][1:]  #173 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_18  #173 (line in Coconut source)
                        if not _coconut_match_kwargs:  #173 (line in Coconut source)
                            _coconut_match_check_4 = True  #173 (line in Coconut source)
                if _coconut_match_check_4:  #173 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #173 (line in Coconut source)

                    return [('"' + rest[:len(rest) - len(t)], t) for _, t in _read_string_body((), rest)]  #174 (line in Coconut source)

            if not _coconut_match_check_4:  #176 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #176 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #176 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #176 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_19  #176 (line in Coconut source)
                    if not _coconut_match_kwargs:  #176 (line in Coconut source)
                        _coconut_match_check_4 = True  #176 (line in Coconut source)
                if _coconut_match_check_4:  #176 (line in Coconut source)
                    s = _coconut_match_set_name_s  #176 (line in Coconut source)
                    if s[0] in _single_chars:  #176 (line in Coconut source)

                        return [(s[0], s[1:]),]  #176 (line in Coconut source)
                    else:  #176 (line in Coconut source)
                        _coconut_match_check_4 = False  #176 (line in Coconut source)

            if not _coconut_match_check_4:  #177 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #177 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #177 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #177 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_20  #177 (line in Coconut source)
                    if not _coconut_match_kwargs:  #177 (line in Coconut source)
                        _coconut_match_check_4 = True  #177 (line in Coconut source)
                if _coconut_match_check_4:  #177 (line in Coconut source)
                    s = _coconut_match_set_name_s  #177 (line in Coconut source)
                    if s[0] in _symbol_chars:  #177 (line in Coconut source)

                        return [_span(lambda x: x in _symbol_chars, s),]  #177 (line in Coconut source)
                    else:  #177 (line in Coconut source)
                        _coconut_match_check_4 = False  #177 (line in Coconut source)

            if not _coconut_match_check_4:  #178 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #178 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #178 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #178 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_21  #178 (line in Coconut source)
                    if not _coconut_match_kwargs:  #178 (line in Coconut source)
                        _coconut_match_check_4 = True  #178 (line in Coconut source)
                if _coconut_match_check_4:  #178 (line in Coconut source)
                    s = _coconut_match_set_name_s  #178 (line in Coconut source)
                    if s[0].isalpha():  #178 (line in Coconut source)

                        return [_span(_is_id_char, s),]  #178 (line in Coconut source)
                    else:  #178 (line in Coconut source)
                        _coconut_match_check_4 = False  #178 (line in Coconut source)

            if not _coconut_match_check_4:  #179 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #179 (line in Coconut source)
                if _coconut_match_args_len == 1:  #179 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("0")):  #179 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_args[0][1:]  #179 (line in Coconut source)
                        _coconut_match_set_name_based = _coconut_match_temp_22  #179 (line in Coconut source)
                        if not _coconut_match_kwargs:  #179 (line in Coconut source)
                            _coconut_match_check_4 = True  #179 (line in Coconut source)
                if _coconut_match_check_4:  #179 (line in Coconut source)
                    based = _coconut_match_set_name_based  #179 (line in Coconut source)
                    if based[:1].lower() in _base_digits and based[1:2] and based[1] in _base_digits[based[0].lower()]:  #181 (line in Coconut source)

                        _coconut_where_ds_2, _coconut_where_rest_2 = _span(lambda x: x in _base_digits[based[0].lower()], based[1:])  #186 (line in Coconut source)
                        return [("0" + based[0] + _coconut_where_ds_2, _coconut_where_rest_2),]  #185 (line in Coconut source)

                    else:  #181 (line in Coconut source)
                        _coconut_match_check_4 = False  #179 (line in Coconut source)

            if not _coconut_match_check_4:  #187 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #187 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #187 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #187 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_23  #187 (line in Coconut source)
                    if not _coconut_match_kwargs:  #187 (line in Coconut source)
                        _coconut_match_check_4 = True  #187 (line in Coconut source)
                if _coconut_match_check_4:  #187 (line in Coconut source)
                    s = _coconut_match_set_name_s  #187 (line in Coconut source)
                    if s[0].isdigit():  #187 (line in Coconut source)

                        _coconut_where_ds_3, _coconut_where_t_0 = _span(((lambda _coconut_obj: _coconut_obj.isdigit()) if TYPE_CHECKING else _coconut.operator.methodcaller("isdigit")), s)  #189 (line in Coconut source)
                        return [(_coconut_where_ds_3 + fe, u) for fe, u in _lex_frac_exp(_coconut_where_t_0)]  #188 (line in Coconut source)

                    else:  #187 (line in Coconut source)
                        _coconut_match_check_4 = False  #187 (line in Coconut source)

            if not _coconut_match_check_4:  #190 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #190 (line in Coconut source)
                if _coconut_match_args_len == 1:  #190 (line in Coconut source)
                    if not _coconut_match_kwargs:  #190 (line in Coconut source)
                        _coconut_match_check_4 = True  #190 (line in Coconut source)
                if _coconut_match_check_4:  #190 (line in Coconut source)

                    return []  #190 (line in Coconut source)






            if _coconut_match_check_4 is False:  #159 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def lex:', _coconut_match_args, _coconut_match_kwargs)  #159 (line in Coconut source)
            return None  #159 (line in Coconut source)

    _coconut_recursive_func_1 = lex  #159 (line in Coconut source)



def _expect(token: str, s: str) -> _coconut.typing.Optional[str]:  #196 (line in Coconut source)
    """The rest of s after token, if token comes next."""  #197 (line in Coconut source)
    _coconut_match_to_0 = lex(s)  #198 (line in Coconut source)
    _coconut_match_check_5 = False  #198 (line in Coconut source)
    if TYPE_CHECKING:  #198 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #198 (line in Coconut source)
        rest = _coconut_sentinel  #198 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_to_0) == 1):  #198 (line in Coconut source)
        _coconut_match_temp_24 = _coconut_match_to_0[0]  #198 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_24) == 2) and (_coconut_match_temp_24[0] == token):  #198 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_24[1]  #198 (line in Coconut source)
            _coconut_match_check_5 = True  #198 (line in Coconut source)
    if _coconut_match_check_5:  #198 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #198 (line in Coconut source)
    if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)):  #198 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'match [(==token, rest)] in lex(s):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #198 (line in Coconut source)
    if _coconut_match_check_5:  #198 (line in Coconut source)
        return rest  #199 (line in Coconut source)
    return None  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expect)  #196 (line in Coconut source)


def _after(tokens: _coconut.typing.Iterable[str], s: str) -> _coconut.typing.Sequence[str]:  #203 (line in Coconut source)
    """The rest of s after tokens, if they come next (as a list of zero or one strs)."""  #204 (line in Coconut source)
    return reduce(  #205 (line in Coconut source)
        lambda rests, token: [  #206 (line in Coconut source)
            u for t in rests for u in (_expect(token, t),) if u is not None],  #207 (line in Coconut source)
        tokens,  #209 (line in Coconut source)
        [s,])  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after)  #203 (line in Coconut source)


if TYPE_CHECKING:  #214 (line in Coconut source)
    def _read_number_token(token: str) -> T.Any:  #214 (line in Coconut source)

        if token[:2].lower() in ("0x", "0o", "0b"):  #216 (line in Coconut source)
            return int(token, 0)  #216 (line in Coconut source)
        if any((c in token for c in ".eE")):  #217 (line in Coconut source)
            return float(token)  #217 (line in Coconut source)
        return int(token)  #218 (line in Coconut source)


# A "fromList [...]" is read before its type is known, which can be one that
# keeps the order of the list, or its duplicates.


else:  #214 (line in Coconut source)
    @_coconut_match_params('0 token', {"token": 'str', "return": 'T.Any'})  #214 (line in Coconut source)
    def _read_number_token(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #214 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #214 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #214 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #214 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #214 (line in Coconut source)
        if not _coconut_match_check_6:  #216 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #216 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("token" in _coconut_match_kwargs)):  #216 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("token")  #216 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_25  #216 (line in Coconut source)
                if not _coconut_match_kwargs:  #216 (line in Coconut source)
                    _coconut_match_check_6 = True  #216 (line in Coconut source)
            if _coconut_match_check_6:  #216 (line in Coconut source)
                token = _coconut_match_set_name_token  #216 (line in Coconut source)
                if token[:2].lower() in ("0x", "0o", "0b"):  #216 (line in Coconut source)

                    return int(token, 0)  #216 (line in Coconut source)
                else:  #216 (line in Coconut source)
                    _coconut_match_check_6 = False  #216 (line in Coconut source)

        if not _coconut_match_check_6:  #217 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #217 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("token" in _coconut_match_kwargs)):  #217 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("token")  #217 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_26  #217 (line in Coconut source)
                if not _coconut_match_kwargs:  #217 (line in Coconut source)
                    _coconut_match_check_6 = True  #217 (line in Coconut source)
            if _coconut_match_check_6:  #217 (line in Coconut source)
                token = _coconut_match_set_name_token  #217 (line in Coconut source)
                if any((c in token for c in ".eE")):  #217 (line in Coconut source)

                    return float(token)  #217 (line in Coconut source)
                else:  #217 (line in Coconut source)
                    _coconut_match_check_6 = False  #217 (line in Coconut source)

        if not _coconut_match_check_6:  #218 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #218 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("token" in _coconut_match_kwargs)):  #218 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("token")  #218 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_27  #218 (line in Coconut source)
                if not _coconut_match_kwargs:  #218 (line in Coconut source)
                    _coconut_match_check_6 = True  #218 (line in Coconut source)
            if _coconut_match_check_6:  #218 (line in Coconut source)
                token = _coconut_match_set_name_token  #218 (line in Coconut source)

                return int(token)  #218 (line in Coconut source)







        if _coconut_match_check_6 is False:  #214 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_number_token:', _coconut_match_args, _coconut_match_kwargs)  #214 (line in Coconut source)




class _ListedDict(dict):  #225 (line in Coconut source)
    listed: T.List[T.Any]  #226 (line in Coconut source)


    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #226 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #226 (line in Coconut source)

class _ListedSet(set):  #229 (line in Coconut source)
    listed: T.List[T.Any]  #230 (line in Coconut source)


    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #230 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #230 (line in Coconut source)

def _from_list(items: T.List[T.Any]) -> T.Any:  #233 (line in Coconut source)
    """The dict or set of what's in a list, which keeps the list."""  #234 (line in Coconut source)
    pairs = all(((isinstance)(x, tuple) and len(x) == 2 for x in items))  #235 (line in Coconut source)
    found = (  #236 (line in Coconut source)
        _ListedDict(items)  #237 (line in Coconut source)
        if pairs  #238 (line in Coconut source)
        else _ListedSet((tuple(x) if (isinstance)(x, list) else x for x in items)))  #239 (line in Coconut source)
    found.listed = items  # NOQA (setting the field of a new object)  #241 (line in Coconut source)
    return found  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_list)  #233 (line in Coconut source)


if TYPE_CHECKING:  #245 (line in Coconut source)
    @_coconut_tco  #245 (line in Coconut source)
    def _plain(x: T.Any) -> T.Any:  #245 (line in Coconut source)
        """What was read, with ordinary dicts and sets."""  #245 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(_ListedDict, _coconut.typing.cast(_ListedDict, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #248 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #248 (line in Coconut source)
            _coconut_case_x_0 = x  #248 (line in Coconut source)
            return {_plain(k): _plain(v) for k, v in _coconut_case_x_0.items()}  #248 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(_ListedSet, _coconut.typing.cast(_ListedSet, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #249 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #249 (line in Coconut source)
            _coconut_case_x_1 = x  #249 (line in Coconut source)
            return set(map(_plain, _coconut_case_x_1))  #249 (line in Coconut source)
        if _coconut.isinstance(x, list):  #250 (line in Coconut source)
            _coconut_case_x_2 = x  #250 (line in Coconut source)
            return [_plain(y) for y in _coconut_case_x_2]  #250 (line in Coconut source)
        _coconut_case_x_3 = x  #251 (line in Coconut source)
        if type(_coconut_case_x_3) is tuple:  #251 (line in Coconut source)
            return tuple(map(_plain, _coconut_case_x_3))  #251 (line in Coconut source)
        _coconut_case_item_13 = x  #252 (line in Coconut source)
        if _coconut.bool():  #253 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #252 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, tuple)  #253 (line in Coconut source)
            if (hasattr)(_coconut_case_x_4, "_fields"):  #253 (line in Coconut source)
                return type(_coconut_case_x_4)(*map(_plain, tuple.__iter__(_coconut_case_x_4)))  #254 (line in Coconut source)
        _coconut_case_x_5 = _coconut_sentinel  #255 (line in Coconut source)
        return _coconut_case_x_5  #255 (line in Coconut source)


else:  #245 (line in Coconut source)
    @_coconut_tco  #245 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.Any'})  #246 (line in Coconut source)
    def _plain(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #245 (line in Coconut source)
        """What was read, with ordinary dicts and sets."""  #245 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #245 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #245 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #245 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #245 (line in Coconut source)
        if not _coconut_match_check_7:  #248 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #248 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #248 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #248 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_28, _ListedDict):  #248 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_28  #248 (line in Coconut source)
                    if not _coconut_match_kwargs:  #248 (line in Coconut source)
                        _coconut_match_check_7 = True  #248 (line in Coconut source)
            if _coconut_match_check_7:  #248 (line in Coconut source)
                x = _coconut_match_set_name_x  #248 (line in Coconut source)

                return {_plain(k): _plain(v) for k, v in x.items()}  #248 (line in Coconut source)

        if not _coconut_match_check_7:  #249 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #249 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #249 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #249 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_29, _ListedSet):  #249 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_29  #249 (line in Coconut source)
                    if not _coconut_match_kwargs:  #249 (line in Coconut source)
                        _coconut_match_check_7 = True  #249 (line in Coconut source)
            if _coconut_match_check_7:  #249 (line in Coconut source)
                x = _coconut_match_set_name_x  #249 (line in Coconut source)

                return set(map(_plain, x))  #249 (line in Coconut source)

        if not _coconut_match_check_7:  #250 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #250 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #250 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #250 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_30, list):  #250 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_30  #250 (line in Coconut source)
                    if not _coconut_match_kwargs:  #250 (line in Coconut source)
                        _coconut_match_check_7 = True  #250 (line in Coconut source)
            if _coconut_match_check_7:  #250 (line in Coconut source)
                x = _coconut_match_set_name_x  #250 (line in Coconut source)

                return [_plain(y) for y in x]  #250 (line in Coconut source)

        if not _coconut_match_check_7:  #251 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #251 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #251 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #251 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_31  #251 (line in Coconut source)
                if not _coconut_match_kwargs:  #251 (line in Coconut source)
                    _coconut_match_check_7 = True  #251 (line in Coconut source)
            if _coconut_match_check_7:  #251 (line in Coconut source)
                x = _coconut_match_set_name_x  #251 (line in Coconut source)
                if type(x) is tuple:  #251 (line in Coconut source)

                    return tuple(map(_plain, x))  #251 (line in Coconut source)
                else:  #251 (line in Coconut source)
                    _coconut_match_check_7 = False  #251 (line in Coconut source)

        if not _coconut_match_check_7:  #252 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #252 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #252 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #252 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_32, tuple):  #252 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_32  #252 (line in Coconut source)
                    if not _coconut_match_kwargs:  #252 (line in Coconut source)
                        _coconut_match_check_7 = True  #252 (line in Coconut source)
            if _coconut_match_check_7:  #252 (line in Coconut source)
                x = _coconut_match_set_name_x  #252 (line in Coconut source)
                if (hasattr)(x, "_fields"):  #253 (line in Coconut source)

                    return _coconut_tail_call_of(type(x))(*map(_plain, tuple.__iter__(x)))  #254 (line in Coconut source)
                else:  #253 (line in Coconut source)
                    _coconut_match_check_7 = False  #252 (line in Coconut source)

        if not _coconut_match_check_7:  #255 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #255 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #255 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #255 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_33  #255 (line in Coconut source)
                if not _coconut_match_kwargs:  #255 (line in Coconut source)
                    _coconut_match_check_7 = True  #255 (line in Coconut source)
            if _coconut_match_check_7:  #255 (line in Coconut source)
                x = _coconut_match_set_name_x  #255 (line in Coconut source)

                return x  #255 (line in Coconut source)



        if _coconut_match_check_7 is False:  #245 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _plain:', _coconut_match_args, _coconut_match_kwargs)  #245 (line in Coconut source)




if TYPE_CHECKING:  #258 (line in Coconut source)
    @_coconut_tco  #258 (line in Coconut source)
    def _read_items(close: str, states: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], str])], done: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]:  #258 (line in Coconut source)
        """
    Read the rest of comma-separated sequences up to close: states holds the
    partial parses (items so far, rest of the input), and done the complete
    ones. Tail-recursive, so long lists don't overflow the stack.
    """  #258 (line in Coconut source)

        if _coconut.isinstance(states, _coconut.abc.Sequence) and not _coconut.isinstance(states, (_coconut.str, _coconut.bytes)) and _coconut.len(states) == 0:  #265 (line in Coconut source)
            return done  #265 (line in Coconut source)
        return _read_items(  #266 (line in Coconut source)
            close, [  #267 (line in Coconut source)
                (acc + (x,), u)  #269 (line in Coconut source)
                for acc, t in states  #270 (line in Coconut source)
                for v in _after([",",], t)  #271 (line in Coconut source)
                for x, u in _reads_prec(0, v)],  #272 (line in Coconut source)
            list(done) + [  #274 (line in Coconut source)
                (list(acc), end) for acc, t in states for end in _after([close,], t)])  #275 (line in Coconut source)


else:  #258 (line in Coconut source)
    @_coconut_tco  #258 (line in Coconut source)
    @_coconut_match_params('0 close, states, done', {"close": 'str', "states": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], str])]', "done": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]'})  #263 (line in Coconut source)
    def _read_items(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #258 (line in Coconut source)
        """
    Read the rest of comma-separated sequences up to close: states holds the
    partial parses (items so far, rest of the input), and done the complete
    ones. Tail-recursive, so long lists don't overflow the stack.
    """  #258 (line in Coconut source)
        def _coconut_mock_2(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #258 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #258 (line in Coconut source)
        while True:  #258 (line in Coconut source)

            _coconut_match_check_8 = False  # type: _coconut.bool  #258 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #258 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #258 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #258 (line in Coconut source)
            if not _coconut_match_check_8:  #265 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #265 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #265 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[1]  #265 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #265 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list) or _coconut.isinstance(_coconut_match_temp_34, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_34) == 0):  #265 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_35  #265 (line in Coconut source)
                        if not _coconut_match_kwargs:  #265 (line in Coconut source)
                            _coconut_match_check_8 = True  #265 (line in Coconut source)
                if _coconut_match_check_8:  #265 (line in Coconut source)
                    done = _coconut_match_set_name_done  #265 (line in Coconut source)
                    if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_34, _coconut.str_like_types)):  #265 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _read_items:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #265 (line in Coconut source)

                    return done  #265 (line in Coconut source)

            if not _coconut_match_check_8:  #266 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #266 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("close" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("states" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #266 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("close")  #266 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("states")  #266 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #266 (line in Coconut source)
                    _coconut_match_set_name_close = _coconut_match_temp_36  #266 (line in Coconut source)
                    _coconut_match_set_name_states = _coconut_match_temp_37  #266 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_temp_38  #266 (line in Coconut source)
                    if not _coconut_match_kwargs:  #266 (line in Coconut source)
                        _coconut_match_check_8 = True  #266 (line in Coconut source)
                if _coconut_match_check_8:  #266 (line in Coconut source)
                    close = _coconut_match_set_name_close  #266 (line in Coconut source)
                    states = _coconut_match_set_name_states  #266 (line in Coconut source)
                    done = _coconut_match_set_name_done  #266 (line in Coconut source)

                    try:  #266 (line in Coconut source)
                        _coconut_tre_check_0 = _read_items is _coconut_recursive_func_2  #266 (line in Coconut source)
                    except _coconut.NameError:  #266 (line in Coconut source)
                        _coconut_tre_check_0 = False  #266 (line in Coconut source)
                    if _coconut_tre_check_0:  #266 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_2(close, [  #266 (line in Coconut source)
                                (acc + (x,), u)  #269 (line in Coconut source)
                                for acc, t in states  #270 (line in Coconut source)
                                for v in _after([",",], t)  #271 (line in Coconut source)
                                for x, u in _reads_prec(0, v)],  #272 (line in Coconut source)
                            list(done) + [  #274 (line in Coconut source)
                                (list(acc), end) for acc, t in states for end in _after([close,], t)])  #275 (line in Coconut source)
                        continue  #266 (line in Coconut source)
                    else:  #266 (line in Coconut source)
                        return _coconut_tail_call_of(_read_items)(  #266 (line in Coconut source)
                            close, [  #267 (line in Coconut source)
                                (acc + (x,), u)  #269 (line in Coconut source)
                                for acc, t in states  #270 (line in Coconut source)
                                for v in _after([",",], t)  #271 (line in Coconut source)
                                for x, u in _reads_prec(0, v)],  #272 (line in Coconut source)
                            list(done) + [  #274 (line in Coconut source)
                                (list(acc), end) for acc, t in states for end in _after([close,], t)])  #275 (line in Coconut source)




            if _coconut_match_check_8 is False:  #258 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _read_items:', _coconut_match_args, _coconut_match_kwargs)  #258 (line in Coconut source)
            return None  #258 (line in Coconut source)

    _coconut_recursive_func_2 = _read_items  #258 (line in Coconut source)



@_coconut_tco  #280 (line in Coconut source)
def _read_sequence(close: str, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]:  #280 (line in Coconut source)
    """Read a comma-separated sequence up to close (after the opening bracket)."""  #281 (line in Coconut source)
    if TYPE_CHECKING:  #282 (line in Coconut source)
        return [([], end) for end in _after([close,], s)] or _read_items(  #282 (line in Coconut source)
            close, [((x,), t) for x, t in _reads_prec(0, s)], [])  #283 (line in Coconut source)
    else:  #282 (line in Coconut source)
        _coconut_tail_operand_0 = [([], end) for end in _after([close,], s)]  #282 (line in Coconut source)
        if _coconut_tail_operand_0:  #282 (line in Coconut source)
            return _coconut_tail_operand_0  #282 (line in Coconut source)
        return _coconut_tail_call_of(_read_items)(  #282 (line in Coconut source)
            close, [((x,), t) for x, t in _reads_prec(0, s)], [])  #283 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_sequence)  #280 (line in Coconut source)


if TYPE_CHECKING:  #287 (line in Coconut source)
    def _read_constructor_args(con: T.Any, acc: T.Tuple[T.Any, ...], s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #287 (line in Coconut source)
        """Read the rest of a constructor's arguments (after the ones in acc)."""  #287 (line in Coconut source)

        _coconut_case_con_0 = con  #290 (line in Coconut source)
        if len(acc) == len(_coconut_case_con_0._fields):  #290 (line in Coconut source)
            return [(_coconut_case_con_0(*acc), s),]  #290 (line in Coconut source)
        return [  #291 (line in Coconut source)
            r  #292 (line in Coconut source)
            for x, t in _reads_prec(11, s)  #293 (line in Coconut source)
            for r in _read_constructor_args(con, acc + (x,), t)]  #294 (line in Coconut source)


else:  #287 (line in Coconut source)
    @_coconut_match_params('0 con, acc, s', {"con": 'T.Any', "acc": 'T.Tuple[T.Any, ...]', "s": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #287 (line in Coconut source)
    def _read_constructor_args(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #287 (line in Coconut source)
        """Read the rest of a constructor's arguments (after the ones in acc)."""  #287 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #287 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #287 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #287 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #287 (line in Coconut source)
        if not _coconut_match_check_9:  #290 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #290 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #290 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("con")  #290 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("acc")  #290 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #290 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_39  #290 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_40  #290 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_41  #290 (line in Coconut source)
                if not _coconut_match_kwargs:  #290 (line in Coconut source)
                    _coconut_match_check_9 = True  #290 (line in Coconut source)
            if _coconut_match_check_9:  #290 (line in Coconut source)
                con = _coconut_match_set_name_con  #290 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #290 (line in Coconut source)
                s = _coconut_match_set_name_s  #290 (line in Coconut source)
                if len(acc) == len(con._fields):  #290 (line in Coconut source)

                    return [(con(*acc), s),]  #290 (line in Coconut source)
                else:  #290 (line in Coconut source)
                    _coconut_match_check_9 = False  #290 (line in Coconut source)

        if not _coconut_match_check_9:  #291 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #291 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #291 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("con")  #291 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("acc")  #291 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #291 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_42  #291 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_43  #291 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_44  #291 (line in Coconut source)
                if not _coconut_match_kwargs:  #291 (line in Coconut source)
                    _coconut_match_check_9 = True  #291 (line in Coconut source)
            if _coconut_match_check_9:  #291 (line in Coconut source)
                con = _coconut_match_set_name_con  #291 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #291 (line in Coconut source)
                s = _coconut_match_set_name_s  #291 (line in Coconut source)

                return [r  #292 (line in Coconut source)
                    for x, t in _reads_prec(11, s)  #293 (line in Coconut source)
                    for r in _read_constructor_args(con, acc + (x,), t)]  #294 (line in Coconut source)



        if _coconut_match_check_9 is False:  #287 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_constructor_args:', _coconut_match_args, _coconut_match_kwargs)  #287 (line in Coconut source)




if TYPE_CHECKING:  #298 (line in Coconut source)
    def _read_record(con: T.Any, acc: T.Tuple[T.Any, ...], s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #298 (line in Coconut source)
        """Read the rest of the {field = value, ...} part of record syntax (after the fields in acc)."""  #298 (line in Coconut source)

        _coconut_case_con_1 = con  #301 (line in Coconut source)
        if len(acc) == len(_coconut_case_con_1._fields):  #304 (line in Coconut source)
            return [(_coconut_case_con_1(*acc), t) for t in _after(["}",], s)]  #305 (line in Coconut source)
        return [  #306 (line in Coconut source)
            r  #307 (line in Coconut source)
            for t in _after(["," if acc else "{", con._fields[len(acc)], "="], s)  #308 (line in Coconut source)
            for x, u in _reads_prec(0, t)  #309 (line in Coconut source)
            for r in _read_record(con, acc + (x,), u)]  #310 (line in Coconut source)


else:  #298 (line in Coconut source)
    @_coconut_match_params('0 con, acc, s', {"con": 'T.Any', "acc": 'T.Tuple[T.Any, ...]', "s": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #298 (line in Coconut source)
    def _read_record(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #298 (line in Coconut source)
        """Read the rest of the {field = value, ...} part of record syntax (after the fields in acc)."""  #298 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #298 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #298 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #298 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #298 (line in Coconut source)
        if not _coconut_match_check_10:  #301 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #301 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #301 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("con")  #301 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("acc")  #301 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #301 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_45  #301 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_46  #301 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_47  #301 (line in Coconut source)
                if not _coconut_match_kwargs:  #301 (line in Coconut source)
                    _coconut_match_check_10 = True  #301 (line in Coconut source)
            if _coconut_match_check_10:  #301 (line in Coconut source)
                con = _coconut_match_set_name_con  #301 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #301 (line in Coconut source)
                s = _coconut_match_set_name_s  #301 (line in Coconut source)
                if len(acc) == len(con._fields):  #304 (line in Coconut source)

                    return [(con(*acc), t) for t in _after(["}",], s)]  #305 (line in Coconut source)
                else:  #304 (line in Coconut source)
                    _coconut_match_check_10 = False  #301 (line in Coconut source)

        if not _coconut_match_check_10:  #306 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #306 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #306 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("con")  #306 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("acc")  #306 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #306 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_48  #306 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_49  #306 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_50  #306 (line in Coconut source)
                if not _coconut_match_kwargs:  #306 (line in Coconut source)
                    _coconut_match_check_10 = True  #306 (line in Coconut source)
            if _coconut_match_check_10:  #306 (line in Coconut source)
                con = _coconut_match_set_name_con  #306 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #306 (line in Coconut source)
                s = _coconut_match_set_name_s  #306 (line in Coconut source)

                return [r  #307 (line in Coconut source)
                    for t in _after(["," if acc else "{", con._fields[len(acc)], "="], s)  #308 (line in Coconut source)
                    for x, u in _reads_prec(0, t)  #309 (line in Coconut source)
                    for r in _read_record(con, acc + (x,), u)]  #310 (line in Coconut source)



        if _coconut_match_check_10 is False:  #298 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_record:', _coconut_match_args, _coconut_match_kwargs)  #298 (line in Coconut source)




if TYPE_CHECKING:  #314 (line in Coconut source)
    @_coconut_tco  #314 (line in Coconut source)
    def _read_constructor(d: int, con: T.Any, rest: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #314 (line in Coconut source)

        _coconut_case_con_2 = con  #316 (line in Coconut source)
        if not _coconut_case_con_2._fields:  #316 (line in Coconut source)
            return [(_coconut_case_con_2(), rest),]  #316 (line in Coconut source)
        _coconut_case_con_3 = con  #317 (line in Coconut source)
        if getattr(_coconut_case_con_3, "__record_syntax__", False) and d <= 11:  #320 (line in Coconut source)
            return _read_record(_coconut_case_con_3, (), rest)  #321 (line in Coconut source)
        _coconut_case_con_4 = _coconut_sentinel  #322 (line in Coconut source)
        if d <= 10:  #322 (line in Coconut source)
            return _read_constructor_args(_coconut_case_con_4, (), rest)  #322 (line in Coconut source)
        return []  #323 (line in Coconut source)


else:  #314 (line in Coconut source)
    @_coconut_tco  #314 (line in Coconut source)
    @_coconut_match_params('0 d, con, rest', {"d": 'int', "con": 'T.Any', "rest": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #315 (line in Coconut source)
    def _read_constructor(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #314 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #314 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #314 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #314 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #314 (line in Coconut source)
        if not _coconut_match_check_11:  #316 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #316 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #316 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("con")  #316 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #316 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_51  #316 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_52  #316 (line in Coconut source)
                if not _coconut_match_kwargs:  #316 (line in Coconut source)
                    _coconut_match_check_11 = True  #316 (line in Coconut source)
            if _coconut_match_check_11:  #316 (line in Coconut source)
                con = _coconut_match_set_name_con  #316 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #316 (line in Coconut source)
                if not con._fields:  #316 (line in Coconut source)

                    return [(con(), rest),]  #316 (line in Coconut source)
                else:  #316 (line in Coconut source)
                    _coconut_match_check_11 = False  #316 (line in Coconut source)

        if not _coconut_match_check_11:  #317 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #317 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #317 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #317 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("con")  #317 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #317 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_53  #317 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_54  #317 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_55  #317 (line in Coconut source)
                if not _coconut_match_kwargs:  #317 (line in Coconut source)
                    _coconut_match_check_11 = True  #317 (line in Coconut source)
            if _coconut_match_check_11:  #317 (line in Coconut source)
                d = _coconut_match_set_name_d  #317 (line in Coconut source)
                con = _coconut_match_set_name_con  #317 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #317 (line in Coconut source)
                if getattr(con, "__record_syntax__", False) and d <= 11:  #320 (line in Coconut source)

                    return _coconut_tail_call_of(_read_record)(con, (), rest)  #321 (line in Coconut source)
                else:  #320 (line in Coconut source)
                    _coconut_match_check_11 = False  #317 (line in Coconut source)

        if not _coconut_match_check_11:  #322 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #322 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #322 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #322 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("con")  #322 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #322 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_56  #322 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_57  #322 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_58  #322 (line in Coconut source)
                if not _coconut_match_kwargs:  #322 (line in Coconut source)
                    _coconut_match_check_11 = True  #322 (line in Coconut source)
            if _coconut_match_check_11:  #322 (line in Coconut source)
                d = _coconut_match_set_name_d  #322 (line in Coconut source)
                con = _coconut_match_set_name_con  #322 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #322 (line in Coconut source)
                if d <= 10:  #322 (line in Coconut source)

                    return _coconut_tail_call_of(_read_constructor_args)(con, (), rest)  #322 (line in Coconut source)
                else:  #322 (line in Coconut source)
                    _coconut_match_check_11 = False  #322 (line in Coconut source)

        if not _coconut_match_check_11:  #323 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #323 (line in Coconut source)
            if _coconut_match_args_len == 3:  #323 (line in Coconut source)
                if not _coconut_match_kwargs:  #323 (line in Coconut source)
                    _coconut_match_check_11 = True  #323 (line in Coconut source)
            if _coconut_match_check_11:  #323 (line in Coconut source)

                return []  #323 (line in Coconut source)



        if _coconut_match_check_11 is False:  #314 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_constructor:', _coconut_match_args, _coconut_match_kwargs)  #314 (line in Coconut source)




if TYPE_CHECKING:  #326 (line in Coconut source)
    @_coconut_tco  #326 (line in Coconut source)
    def _read_token(d: int, token: str, rest: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #326 (line in Coconut source)
        """Read the value that starts with token (with rest after it) at precedence d."""  #326 (line in Coconut source)

        if token == "":  #329 (line in Coconut source)
            return []  #329 (line in Coconut source)
        if token == "(":  #330 (line in Coconut source)
            return [(items[0] if len(items) == 1 else tuple(items), t)  #331 (line in Coconut source)
                for items, t in _read_sequence(")", rest)]  #332 (line in Coconut source)
        if token == "[":  #334 (line in Coconut source)
            return _read_sequence("]", rest)  #334 (line in Coconut source)
        if token[0].isdigit():  #335 (line in Coconut source)
            return [(_read_number_token(token), rest),]  #335 (line in Coconut source)
        if token == "-":  #336 (line in Coconut source)
            if d <= 6:  #336 (line in Coconut source)
                return [(-x, t) for x, t in _read_atom(7, rest) if (isinstance)(x, (int, float, _Fraction))]  #337 (line in Coconut source)
        _coconut_case_item_14 = token  #339 (line in Coconut source)
        if _coconut.bool():  #339 (line in Coconut source)
            _coconut_case_body_0 = _coconut_sentinel  #339 (line in Coconut source)
            return [(val, rest) for val, _ in _read_string_body((), _coconut_case_body_0)]  #339 (line in Coconut source)
        _coconut_case_item_15 = token  #340 (line in Coconut source)
        if _coconut.bool():  #340 (line in Coconut source)
            _coconut_case_body_1 = _coconut_sentinel  #340 (line in Coconut source)
            return [(c, rest) for c, _ in readLitChar(_coconut_case_body_1[:-1])]  #340 (line in Coconut source)
        if (token == "True" or token == "False"):  #341 (line in Coconut source)
            _coconut_case_token_0 = token  #341 (line in Coconut source)
            return [(_coconut_case_token_0 == "True", rest),]  #341 (line in Coconut source)
        if token == "fromList":  #342 (line in Coconut source)
            if d <= 10:  #342 (line in Coconut source)
                return [(_from_list(items), t)  #343 (line in Coconut source)
                    for items, t in _reads_prec(11, rest)  #344 (line in Coconut source)
                    if (isinstance)(items, list)]  #345 (line in Coconut source)
        if (token == "NaN" or  #347 (line in Coconut source)
            token == "Infinity"):  #348 (line in Coconut source)
            _coconut_case_token_1 = token  #348 (line in Coconut source)
            return [(float(_coconut_case_token_1.lower().replace("infinity", "inf")), rest),]  #348 (line in Coconut source)
        return next(filter(bool, (  #350 (line in Coconut source)
            [r for con in cons for r in _read_constructor(d, con, rest)]  #351 (line in Coconut source)
            for cons in _constructors_named(token))), [])  #352 (line in Coconut source)


else:  #326 (line in Coconut source)
    @_coconut_tco  #326 (line in Coconut source)
    @_coconut_match_params('0 d, token, rest', {"d": 'int', "token": 'str', "rest": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #327 (line in Coconut source)
    def _read_token(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #326 (line in Coconut source)
        """Read the value that starts with token (with rest after it) at precedence d."""  #326 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #326 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #326 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #326 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #326 (line in Coconut source)
        if not _coconut_match_check_12:  #329 (line in Coconut source)
            if _coconut_match_args_len == 3:  #329 (line in Coconut source)
                if _coconut_match_args[1] == "":  #329 (line in Coconut source)
                    if not _coconut_match_kwargs:  #329 (line in Coconut source)
                        _coconut_match_check_12 = True  #329 (line in Coconut source)
            if _coconut_match_check_12:  #329 (line in Coconut source)

                return []  #329 (line in Coconut source)

        if not _coconut_match_check_12:  #330 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #330 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #330 (line in Coconut source)
                if _coconut_match_args[1] == "(":  #330 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #330 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_59  #330 (line in Coconut source)
                    if not _coconut_match_kwargs:  #330 (line in Coconut source)
                        _coconut_match_check_12 = True  #330 (line in Coconut source)
            if _coconut_match_check_12:  #330 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #330 (line in Coconut source)

                return [(items[0] if len(items) == 1 else tuple(items), t)  #331 (line in Coconut source)
                    for items, t in _read_sequence(")", rest)]  #332 (line in Coconut source)

        if not _coconut_match_check_12:  #334 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #334 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #334 (line in Coconut source)
                if _coconut_match_args[1] == "[":  #334 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #334 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_60  #334 (line in Coconut source)
                    if not _coconut_match_kwargs:  #334 (line in Coconut source)
                        _coconut_match_check_12 = True  #334 (line in Coconut source)
            if _coconut_match_check_12:  #334 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #334 (line in Coconut source)

                return _coconut_tail_call_of(_read_sequence)("]", rest)  #334 (line in Coconut source)

        if not _coconut_match_check_12:  #335 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #335 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("token" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #335 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("token")  #335 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #335 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_61  #335 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_62  #335 (line in Coconut source)
                if not _coconut_match_kwargs:  #335 (line in Coconut source)
                    _coconut_match_check_12 = True  #335 (line in Coconut source)
            if _coconut_match_check_12:  #335 (line in Coconut source)
                token = _coconut_match_set_name_token  #335 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #335 (line in Coconut source)
                if token[0].isdigit():  #335 (line in Coconut source)

                    return [(_read_number_token(token), rest),]  #335 (line in Coconut source)
                else:  #335 (line in Coconut source)
                    _coconut_match_check_12 = False  #335 (line in Coconut source)

        if not _coconut_match_check_12:  #336 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #336 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("d" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #336 (line in Coconut source)
                if _coconut_match_args[1] == "-":  #336 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #336 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #336 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_63  #336 (line in Coconut source)
                    if not _coconut_match_kwargs:  #336 (line in Coconut source)
                        _coconut_match_check_12 = True  #336 (line in Coconut source)
            if _coconut_match_check_12:  #336 (line in Coconut source)
                d = _coconut_match_set_name_d  #336 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #336 (line in Coconut source)
                if d <= 6:  #336 (line in Coconut source)

                    return [(-x, t) for x, t in _read_atom(7, rest) if (isinstance)(x, (int, float, _Fraction))]  #337 (line in Coconut source)
                else:  #336 (line in Coconut source)
                    _coconut_match_check_12 = False  #336 (line in Coconut source)

        if not _coconut_match_check_12:  #339 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #339 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #339 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith('"')):  #339 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #339 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_args[1][1:]  #339 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_64  #339 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_65  #339 (line in Coconut source)
                    if not _coconut_match_kwargs:  #339 (line in Coconut source)
                        _coconut_match_check_12 = True  #339 (line in Coconut source)
            if _coconut_match_check_12:  #339 (line in Coconut source)
                body = _coconut_match_set_name_body  #339 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #339 (line in Coconut source)

                return [(val, rest) for val, _ in _read_string_body((), body)]  #339 (line in Coconut source)

        if not _coconut_match_check_12:  #340 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #340 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #340 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith("'")):  #340 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #340 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_args[1][1:]  #340 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_66  #340 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_67  #340 (line in Coconut source)
                    if not _coconut_match_kwargs:  #340 (line in Coconut source)
                        _coconut_match_check_12 = True  #340 (line in Coconut source)
            if _coconut_match_check_12:  #340 (line in Coconut source)
                body = _coconut_match_set_name_body  #340 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #340 (line in Coconut source)

                return [(c, rest) for c, _ in readLitChar(body[:-1])]  #340 (line in Coconut source)

        if not _coconut_match_check_12:  #341 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #341 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("token" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #341 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("token")  #341 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #341 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_68  #341 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_69  #341 (line in Coconut source)
                if not _coconut_match_kwargs:  #341 (line in Coconut source)
                    _coconut_match_check_12 = True  #341 (line in Coconut source)
            if _coconut_match_check_12:  #341 (line in Coconut source)
                _coconut_match_check_12 = False  #341 (line in Coconut source)
                if not _coconut_match_check_12:  #341 (line in Coconut source)
                    if _coconut_match_temp_68 == "True":  #341 (line in Coconut source)
                        _coconut_match_check_12 = True  #341 (line in Coconut source)

                if not _coconut_match_check_12:  #341 (line in Coconut source)
                    if _coconut_match_temp_68 == "False":  #341 (line in Coconut source)
                        _coconut_match_check_12 = True  #341 (line in Coconut source)


            if _coconut_match_check_12:  #341 (line in Coconut source)
                token = _coconut_match_set_name_token  #341 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #341 (line in Coconut source)

                return [(token == "True", rest),]  #341 (line in Coconut source)

        if not _coconut_match_check_12:  #342 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #342 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("d" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #342 (line in Coconut source)
                if _coconut_match_args[1] == "fromList":  #342 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #342 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #342 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_70  #342 (line in Coconut source)
                    if not _coconut_match_kwargs:  #342 (line in Coconut source)
                        _coconut_match_check_12 = True  #342 (line in Coconut source)
            if _coconut_match_check_12:  #342 (line in Coconut source)
                d = _coconut_match_set_name_d  #342 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #342 (line in Coconut source)
                if d <= 10:  #342 (line in Coconut source)

                    return [(_from_list(items), t)  #343 (line in Coconut source)
                        for items, t in _reads_prec(11, rest)  #344 (line in Coconut source)
                        if (isinstance)(items, list)]  #345 (line in Coconut source)
                else:  #342 (line in Coconut source)
                    _coconut_match_check_12 = False  #342 (line in Coconut source)

        if not _coconut_match_check_12:  #347 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #347 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("token" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #347 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("token")  #347 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #347 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_71  #347 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_72  #347 (line in Coconut source)
                if not _coconut_match_kwargs:  #347 (line in Coconut source)
                    _coconut_match_check_12 = True  #347 (line in Coconut source)
            if _coconut_match_check_12:  #347 (line in Coconut source)
                _coconut_match_check_12 = False  #347 (line in Coconut source)
                if not _coconut_match_check_12:  #347 (line in Coconut source)
                    if _coconut_match_temp_71 == "NaN":  #347 (line in Coconut source)
                        _coconut_match_check_12 = True  #347 (line in Coconut source)

                if not _coconut_match_check_12:  #347 (line in Coconut source)
                    if _coconut_match_temp_71 == "Infinity":  #347 (line in Coconut source)
                        _coconut_match_check_12 = True  #347 (line in Coconut source)


            if _coconut_match_check_12:  #347 (line in Coconut source)
                token = _coconut_match_set_name_token  #347 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #347 (line in Coconut source)

                return [(float(token.lower().replace("infinity", "inf")), rest),]  #348 (line in Coconut source)

        if not _coconut_match_check_12:  #350 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #350 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("token" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #350 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #350 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("token")  #350 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #350 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_73  #350 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_74  #350 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_75  #350 (line in Coconut source)
                if not _coconut_match_kwargs:  #350 (line in Coconut source)
                    _coconut_match_check_12 = True  #350 (line in Coconut source)
            if _coconut_match_check_12:  #350 (line in Coconut source)
                d = _coconut_match_set_name_d  #350 (line in Coconut source)
                token = _coconut_match_set_name_token  #350 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #350 (line in Coconut source)

                return next(filter(bool, (  #350 (line in Coconut source)
                    [r for con in cons for r in _read_constructor(d, con, rest)]  #351 (line in Coconut source)
                    for cons in _constructors_named(token))), [])  #352 (line in Coconut source)



        if _coconut_match_check_12 is False:  #326 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_token:', _coconut_match_args, _coconut_match_kwargs)  #326 (line in Coconut source)




def _read_atom(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #356 (line in Coconut source)
    return [r for token, rest in lex(s) for r in _read_token(d, token, rest)]  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_atom)  #356 (line in Coconut source)


if TYPE_CHECKING:  #360 (line in Coconut source)
    def _read_operators(d: int, x: T.Any, t: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #360 (line in Coconut source)
        """Read any operators (%, :+, and infix constructors) that follow x."""  #360 (line in Coconut source)

        _coconut_case_item_16 = x  #363 (line in Coconut source)
        if _coconut.bool():  #363 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_16, int)  #363 (line in Coconut source)
            _coconut_case_x_6 = _coconut_case_item_16  #363 (line in Coconut source)
            if d <= 7 and _after(["%",], t):  #363 (line in Coconut source)
                return [(_Fraction(_coconut_case_x_6, y), v)  #364 (line in Coconut source)
                    for u in _after(["%",], t)  #365 (line in Coconut source)
                    for y, v in _read_atom(8, u)  #366 (line in Coconut source)
                    if (isinstance)(y, int)]  #367 (line in Coconut source)
        _coconut_case_item_17 = x  #369 (line in Coconut source)
        if _coconut.bool():  #369 (line in Coconut source)
            _coconut_case_x_7 = _coconut_sentinel  #369 (line in Coconut source)
            if d <= 6 and _after([":+",], t):  #369 (line in Coconut source)
                return [(complex(_coconut_case_x_7, y), v)  #370 (line in Coconut source)
                    for u in _after([":+",], t)  #371 (line in Coconut source)
                    for y, v in _reads_prec(7, u)  #372 (line in Coconut source)
                    if (isinstance)(y, (int, float))]  #373 (line in Coconut source)
        _coconut_case_x_8 = _coconut_sentinel  #375 (line in Coconut source)
        return (next)((  #375 (line in Coconut source)
            [(con(_coconut_case_x_8, y), v) for u in after_op for y, v in _reads_prec(prec + 1, u)]  #376 (line in Coconut source)
            for op, (prec, con) in readable_infix_constructors.items()  #377 (line in Coconut source)
            if d <= prec  #378 (line in Coconut source)
            for after_op in (_after([op,], t),)  #379 (line in Coconut source)
            if after_op), [(_coconut_case_x_8, t),])  #380 (line in Coconut source)


else:  #360 (line in Coconut source)
    @_coconut_match_params('0 d, x, t', {"d": 'int', "x": 'T.Any', "t": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #360 (line in Coconut source)
    def _read_operators(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #360 (line in Coconut source)
        """Read any operators (%, :+, and infix constructors) that follow x."""  #360 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #360 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #360 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #360 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #360 (line in Coconut source)
        if not _coconut_match_check_13:  #363 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #363 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("t" in _coconut_match_kwargs)):  #363 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #363 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #363 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t")  #363 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_76  #363 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_78  #363 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_77, int):  #363 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_77  #363 (line in Coconut source)
                    if not _coconut_match_kwargs:  #363 (line in Coconut source)
                        _coconut_match_check_13 = True  #363 (line in Coconut source)
            if _coconut_match_check_13:  #363 (line in Coconut source)
                d = _coconut_match_set_name_d  #363 (line in Coconut source)
                x = _coconut_match_set_name_x  #363 (line in Coconut source)
                t = _coconut_match_set_name_t  #363 (line in Coconut source)
                if d <= 7 and _after(["%",], t):  #363 (line in Coconut source)

                    return [(_Fraction(x, y), v)  #364 (line in Coconut source)
                        for u in _after(["%",], t)  #365 (line in Coconut source)
                        for y, v in _read_atom(8, u)  #366 (line in Coconut source)
                        if (isinstance)(y, int)]  #367 (line in Coconut source)
                else:  #363 (line in Coconut source)
                    _coconut_match_check_13 = False  #363 (line in Coconut source)

        if not _coconut_match_check_13:  #369 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #369 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("t" in _coconut_match_kwargs)):  #369 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #369 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #369 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t")  #369 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_79  #369 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_81  #369 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_80, (int, float)):  #369 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_80  #369 (line in Coconut source)
                    if not _coconut_match_kwargs:  #369 (line in Coconut source)
                        _coconut_match_check_13 = True  #369 (line in Coconut source)
            if _coconut_match_check_13:  #369 (line in Coconut source)
                d = _coconut_match_set_name_d  #369 (line in Coconut source)
                x = _coconut_match_set_name_x  #369 (line in Coconut source)
                t = _coconut_match_set_name_t  #369 (line in Coconut source)
                if d <= 6 and _after([":+",], t):  #369 (line in Coconut source)

                    return [(complex(x, y), v)  #370 (line in Coconut source)
                        for u in _after([":+",], t)  #371 (line in Coconut source)
                        for y, v in _reads_prec(7, u)  #372 (line in Coconut source)
                        if (isinstance)(y, (int, float))]  #373 (line in Coconut source)
                else:  #369 (line in Coconut source)
                    _coconut_match_check_13 = False  #369 (line in Coconut source)

        if not _coconut_match_check_13:  #375 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #375 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("t" in _coconut_match_kwargs)):  #375 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #375 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #375 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t")  #375 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_82  #375 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_83  #375 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_84  #375 (line in Coconut source)
                if not _coconut_match_kwargs:  #375 (line in Coconut source)
                    _coconut_match_check_13 = True  #375 (line in Coconut source)
            if _coconut_match_check_13:  #375 (line in Coconut source)
                d = _coconut_match_set_name_d  #375 (line in Coconut source)
                x = _coconut_match_set_name_x  #375 (line in Coconut source)
                t = _coconut_match_set_name_t  #375 (line in Coconut source)

                return (next)((  #381 (line in Coconut source)
                    [(con(x, y), v) for u in after_op for y, v in _reads_prec(prec + 1, u)]  #376 (line in Coconut source)
                    for op, (prec, con) in readable_infix_constructors.items()  #377 (line in Coconut source)
                    if d <= prec  #378 (line in Coconut source)
                    for after_op in (_after([op,], t),)  #379 (line in Coconut source)
                    if after_op), [(x, t),])  #380 (line in Coconut source)



        if _coconut_match_check_13 is False:  #360 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_operators:', _coconut_match_args, _coconut_match_kwargs)  #360 (line in Coconut source)




def _reads_prec(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #384 (line in Coconut source)
    """readsPrec, whose dicts and sets still know the lists that they were read from."""  #385 (line in Coconut source)
    return (  #386 (line in Coconut source)
        [r for x, t in _read_atom(d, s) for r in _read_operators(d, x, t)]  #387 (line in Coconut source)
        or [  #388 (line in Coconut source)
            (x, v)  #389 (line in Coconut source)
            for t in _after(["(",], s)  #390 (line in Coconut source)
            for x, u in _reads_prec(0, t)  #391 (line in Coconut source)
            for v in _after([")",], u)])  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reads_prec)  #384 (line in Coconut source)


@_coconut_tco  #397 (line in Coconut source)
def readsPrec(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #397 (line in Coconut source)
    """
    readsPrec :: Read a => Int -> ReadS a
    -- d is the operator precedence of the enclosing context (0-11)
    """  #401 (line in Coconut source)
    if "fromList" in s:  #404 (line in Coconut source)
        return [(_plain(x), t) for x, t in _reads_prec(d, s)]  #403 (line in Coconut source)
    return _coconut_tail_call_of(_reads_prec)(d, s)  #404 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readsPrec)  #397 (line in Coconut source)


@_coconut_tco  #409 (line in Coconut source)
def reads(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #409 (line in Coconut source)
    """
    reads :: Read a => ReadS a
    """  #412 (line in Coconut source)
    return _coconut_tail_call_of(readsPrec)(0, s)  #413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reads)  #409 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #416 (line in Coconut source)

def readParen(mandatory: bool, g: ReadS[_coconut_typevar_A_1]) -> ReadS[_coconut_typevar_A_1]:  #416 (line in Coconut source)
    """
    readParen :: Bool -> ReadS a -> ReadS a
    -- readParen(True, g) reads what g reads inside of mandatory parentheses,
    --  and readParen(False, g) inside of optional ones
    """  #421 (line in Coconut source)

    def optional(r: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_1, str])]:  #423 (line in Coconut source)
        return list(g(r)) + list(mandatory_(r))  #424 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(optional, None, lambda: {"str": lambda: str, "_coconut": lambda: _coconut, "_coconut_typevar_A_1": lambda: _coconut_typevar_A_1})  #423 (line in Coconut source)


    def mandatory_(r: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_1, str])]:  #426 (line in Coconut source)
        return [  #427 (line in Coconut source)
            (x, v)  #428 (line in Coconut source)
            for s in _after(["(",], r)  #429 (line in Coconut source)
            for x, t in optional(s)  #430 (line in Coconut source)
            for v in _after([")",], t)]  #431 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(mandatory_, None, lambda: {"str": lambda: str, "_coconut": lambda: _coconut, "_coconut_typevar_A_1": lambda: _coconut_typevar_A_1})  #426 (line in Coconut source)


    return mandatory_ if mandatory else optional  #434 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readParen)  #416 (line in Coconut source)


def readList(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]:  #437 (line in Coconut source)
    """
    readList :: Read a => ReadS [a]
    """  #440 (line in Coconut source)
    return [r for r in reads(s) if (isinstance)(r[0], list)]  #441 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readList)  #437 (line in Coconut source)


def _mismatch(x: T.Any, typ: T.Any) -> T.Never:  #444 (line in Coconut source)
    raise ValueError(  #445 (line in Coconut source)
        f"Prelude.read: no parse (expected {getattr(typ, '__name__', typ)} but got {x!r})")  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mismatch)  #444 (line in Coconut source)


@_coconut_tco  #450 (line in Coconut source)
def _convert(x: T.Any, typ: T.Any) -> T.Any:  #450 (line in Coconut source)
    """What was read as x, as a typ."""  #451 (line in Coconut source)
    if typ is None:  #452 (line in Coconut source)
        return _coconut_tail_call_of(_plain)(x)  #453 (line in Coconut source)
    origin, args = type_parts(typ)  #454 (line in Coconut source)
    return _coconut_tail_call_of(_convert_to)(x, origin, args, typ)  #455 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_convert)  #450 (line in Coconut source)


def _is_kind(origin: T.Any, kinds: T.Any) -> bool:  #458 (line in Coconut source)
    return (isinstance)(origin, type) and (issubclass)(origin, kinds)  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_kind)  #458 (line in Coconut source)


if TYPE_CHECKING:  #462 (line in Coconut source)
    @_coconut_tco  #462 (line in Coconut source)
    def _convert_to(x: T.Any, origin: T.Any, args: T.Tuple[T.Any, ...], typ: T.Any) -> T.Any:  #462 (line in Coconut source)
        """_convert, for a type with this origin and these arguments."""  #462 (line in Coconut source)

        if _coconut.bool():  #465 (line in Coconut source)
            return _plain(x)  #465 (line in Coconut source)
        _coconut_case_item_18 = x  #466 (line in Coconut source)
        if _coconut.bool():  #470 (line in Coconut source)
            _coconut_case_x_9 = _coconut_sentinel  #466 (line in Coconut source)
            _coconut_case_origin_0 = origin  #470 (line in Coconut source)
            if (defines)(_coconut_case_origin_0, "__fromList__"):  #470 (line in Coconut source)
                _coconut_where_elem_0 = tuple[args] if len(args) > 1 else args[0] if args else None  # type: ignore  #473 (line in Coconut source)
# (going through repr takes a float as the number that was written)
                return method(_coconut_case_origin_0, "__fromList__")([_convert(y, _coconut_where_elem_0) for y in _coconut_case_x_9.listed])  #472 (line in Coconut source)

        _coconut_case_item_19 = x  #475 (line in Coconut source)
        if _coconut.bool():  #479 (line in Coconut source)
            _coconut_case_x_10 = _coconut_case_origin_1 = _coconut_sentinel  #475 (line in Coconut source)
            if (defines)(_coconut_case_origin_1, "__fromRational__"):  #479 (line in Coconut source)
                return method(_coconut_case_origin_1, "__fromRational__")(_Fraction(repr(_coconut_case_x_10)))  #481 (line in Coconut source)
        if _coconut.bool():  #482 (line in Coconut source)
            _coconut_case_x_11 = _coconut_sentinel  #482 (line in Coconut source)
            return _convert_to_any(_coconut_case_x_11, args, typ)  #482 (line in Coconut source)
        _coconut_case_item_20 = x  #483 (line in Coconut source)
        if _coconut.bool():  #484 (line in Coconut source)
            _coconut_case_x_12 = _coconut_case_origin_2 = _coconut_sentinel  #483 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_20, bool)  #484 (line in Coconut source)
            _coconut_case_typ_0 = typ  #487 (line in Coconut source)
            if _coconut_case_origin_2 in (int, float, complex):  #487 (line in Coconut source)
                return _mismatch(_coconut_case_x_12, _coconut_case_typ_0)  #488 (line in Coconut source)
        _coconut_case_item_21 = x  #489 (line in Coconut source)
        if _coconut.bool():  #490 (line in Coconut source)
            _coconut_case_x_13 = _coconut_case_origin_3 = _coconut_sentinel  #489 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_21, int)  #490 (line in Coconut source)
            if _is_kind(_coconut_case_origin_3, (float, _Fraction)):  #493 (line in Coconut source)
                return _coconut_case_origin_3(_coconut_case_x_13)  #493 (line in Coconut source)
        _coconut_case_item_22 = x  #495 (line in Coconut source)
        if _coconut.bool():  #499 (line in Coconut source)
            _coconut_case_x_14 = _coconut_case_origin_4 = _coconut_sentinel  #495 (line in Coconut source)
            if _is_kind(_coconut_case_origin_4, complex):  #499 (line in Coconut source)
                return complex(_coconut_case_x_14)  #499 (line in Coconut source)
        _coconut_case_item_23 = x  #501 (line in Coconut source)
        if _coconut.bool():  #505 (line in Coconut source)
            _coconut_case_x_15 = _coconut_case_origin_5 = _coconut_sentinel  #501 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_23, int)  #505 (line in Coconut source)
            _coconut_case_typ_1 = typ  #505 (line in Coconut source)
            if _is_kind(_coconut_case_origin_5, int) and _coconut_case_origin_5 not in (int, bool):  #505 (line in Coconut source)
                try:  #507 (line in Coconut source)
                    return _coconut_case_origin_5(_coconut_case_x_15)  #508 (line in Coconut source)
                except (ArithmeticError, ValueError):  #509 (line in Coconut source)
                    _mismatch(_coconut_case_x_15, _coconut_case_typ_1)  #510 (line in Coconut source)
# Python has several types for what Haskell would write as a list

                return None  #501 (line in Coconut source)
        _coconut_case_item_24 = x  #512 (line in Coconut source)
        _coconut_case_item_25 = origin  #512 (line in Coconut source)
        _coconut_case_item_26 = args  #512 (line in Coconut source)
        if _coconut.bool():  #513 (line in Coconut source)
            _coconut_case_x_16 = _coconut_sentinel  #512 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_24, list)  #513 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_26, _coconut.abc.Sequence)  #512 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_26) == 2  #512 (line in Coconut source)
            _coconut_case_item_27 = _coconut_case_item_26[1]  # pyright: ignore[reportGeneralTypeIssues]  #512 (line in Coconut source)
            _coconut_case_elem_0 = _coconut_case_item_26[0]  # pyright: ignore[reportGeneralTypeIssues]  #512 (line in Coconut source)
            return tuple((_convert(y, _coconut_case_elem_0) for y in _coconut_case_x_16))  #517 (line in Coconut source)
        _coconut_case_item_28 = origin  #518 (line in Coconut source)
        if _coconut.bool():  #518 (line in Coconut source)
            _coconut_case_x_17 = _coconut_sentinel  #518 (line in Coconut source)
            _coconut_case_typ_2 = typ  #518 (line in Coconut source)
            if type(_coconut_case_x_17) is tuple and args and args[-1] is not ...:  #518 (line in Coconut source)
                return tuple(map(_convert, _coconut_case_x_17, args)) if len(_coconut_case_x_17) == len(args) else _mismatch(_coconut_case_x_17, _coconut_case_typ_2)  #519 (line in Coconut source)
        _coconut_case_item_29 = x  #520 (line in Coconut source)
        _coconut_case_item_30 = args  #520 (line in Coconut source)
        if _coconut.bool():  #520 (line in Coconut source)
            _coconut_case_x_18 = _coconut_case_origin_6 = _coconut_sentinel  #520 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_29, list)  #520 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_30, _coconut.abc.Sequence)  #520 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_30) == 1  #520 (line in Coconut source)
            _coconut_case_elem_1 = _coconut_case_item_30[0]  # pyright: ignore[reportGeneralTypeIssues]  #520 (line in Coconut source)
            if _is_kind(list, _coconut_case_origin_6):  #524 (line in Coconut source)
                return [_convert(y, _coconut_case_elem_1) for y in _coconut_case_x_18]  #525 (line in Coconut source)
# (the items of a set of pairs look like those of a dict)
        _coconut_case_item_31 = x  #527 (line in Coconut source)
        if _coconut.bool():  #531 (line in Coconut source)
            _coconut_case_x_19 = _coconut_case_origin_7 = _coconut_case_args_0 = _coconut_sentinel  #527 (line in Coconut source)
            if _is_kind(_coconut_case_origin_7, _Set):  #531 (line in Coconut source)
                return (  #533 (line in Coconut source)
                    (frozenset if _coconut_case_origin_7 is frozenset else ident))(  #534 (line in Coconut source)
                    {_convert(y, elem) for y in _coconut_case_x_19.listed for elem in _coconut_case_args_0 or (None,)})  #533 (line in Coconut source)
        _coconut_case_item_32 = x  #536 (line in Coconut source)
        if _coconut.bool():  #536 (line in Coconut source)
            _coconut_case_x_20 = _coconut_case_origin_8 = _coconut_case_args_1 = _coconut_sentinel  #536 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_32, dict)  #536 (line in Coconut source)
            if _is_kind(_coconut_case_origin_8, _Mapping):  #536 (line in Coconut source)
                _coconut_where_key_0, _coconut_where_value_0 = _coconut_case_args_1 or (None, None)  #538 (line in Coconut source)
                return ((frozendict if _coconut_case_origin_8 is frozendict else ident))({_convert(k, _coconut_where_key_0): _convert(v, _coconut_where_value_0) for k, v in _coconut_case_x_20.items()})  #537 (line in Coconut source)

        _coconut_case_x_21 = _coconut_case_origin_9 = _coconut_case_args_2 = _coconut_sentinel  #539 (line in Coconut source)
        if (hasattr)(_coconut_case_x_21, "_fields") and _is_kind(type(_coconut_case_x_21), _coconut_case_origin_9):  #539 (line in Coconut source)
            return type(_coconut_case_x_21)(  #540 (line in Coconut source)
                *map(_convert, tuple.__iter__(_coconut_case_x_21), _types_of_fields(type(_coconut_case_x_21), _coconut_case_args_2, _coconut_case_origin_9)))  #541 (line in Coconut source)
        _coconut_case_item_33 = origin  #543 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(type, _coconut.typing.cast(type, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #543 (line in Coconut source)
        if _coconut.bool():  #547 (line in Coconut source)
            _coconut_case_x_22 = _coconut_case_origin_10 = _coconut_sentinel  #543 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_33, _coconut_case_instance_2)  #547 (line in Coconut source)
            _coconut_case_typ_3 = typ  #547 (line in Coconut source)
            if not getattr(_coconut_case_origin_10, "_is_protocol", False):  #547 (line in Coconut source)
                return _coconut_case_x_22 if (isinstance)(_coconut_case_x_22, _coconut_case_origin_10) else _mismatch(_coconut_case_x_22, _coconut_case_typ_3)  #549 (line in Coconut source)
# a type variable, or something else that a value can't be checked against
        _coconut_case_x_23 = _coconut_sentinel  #551 (line in Coconut source)
        return _plain(_coconut_case_x_23)  #551 (line in Coconut source)


else:  #462 (line in Coconut source)
    @_coconut_tco  #462 (line in Coconut source)
    @_coconut_match_params('0 x, origin, args, typ', {"x": 'T.Any', "origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "typ": 'T.Any', "return": 'T.Any'})  #463 (line in Coconut source)
    def _convert_to(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #462 (line in Coconut source)
        """_convert, for a type with this origin and these arguments."""  #462 (line in Coconut source)

        _coconut_match_check_14 = False  # type: _coconut.bool  #462 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #462 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #462 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #462 (line in Coconut source)
        if not _coconut_match_check_14:  #465 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs):  #465 (line in Coconut source)
                if _coconut_match_args[1] == T.Any:  #465 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #465 (line in Coconut source)
                    if not _coconut_match_kwargs:  #465 (line in Coconut source)
                        _coconut_match_check_14 = True  #465 (line in Coconut source)
            if _coconut_match_check_14:  #465 (line in Coconut source)
                x = _coconut_match_set_name_x  #465 (line in Coconut source)

                return _coconut_tail_call_of(_plain)(x)  #465 (line in Coconut source)

        if not _coconut_match_check_14:  #466 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #466 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (_ListedDict, _ListedSet)):  #466 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #466 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #466 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[2]  #466 (line in Coconut source)
                    if not _coconut_match_kwargs:  #466 (line in Coconut source)
                        _coconut_match_check_14 = True  #466 (line in Coconut source)
            if _coconut_match_check_14:  #466 (line in Coconut source)
                x = _coconut_match_set_name_x  #466 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #466 (line in Coconut source)
                args = _coconut_match_set_name_args  #466 (line in Coconut source)
                if (defines)(origin, "__fromList__"):  #470 (line in Coconut source)

                    _coconut_where_elem_0 = tuple[args] if len(args) > 1 else args[0] if args else None  # type: ignore  #473 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__fromList__"))([_convert(y, _coconut_where_elem_0) for y in x.listed])  #472 (line in Coconut source)

                else:  #470 (line in Coconut source)
                    _coconut_match_check_14 = False  #466 (line in Coconut source)

        if not _coconut_match_check_14:  #475 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #475 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (int, float)):  #475 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #475 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #475 (line in Coconut source)
                    if not _coconut_match_kwargs:  #475 (line in Coconut source)
                        _coconut_match_check_14 = True  #475 (line in Coconut source)
            if _coconut_match_check_14:  #475 (line in Coconut source)
                x = _coconut_match_set_name_x  #475 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #475 (line in Coconut source)
                if (defines)(origin, "__fromRational__"):  #479 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__fromRational__"))(_Fraction(repr(x)))  #481 (line in Coconut source)
                else:  #479 (line in Coconut source)
                    _coconut_match_check_14 = False  #475 (line in Coconut source)

        if not _coconut_match_check_14:  #482 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #482 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("x" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("typ" in _coconut_match_kwargs)):  #482 (line in Coconut source)
                if _coconut_match_args[1] == T.Union:  #482 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #482 (line in Coconut source)
                    _coconut_match_temp_85 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #482 (line in Coconut source)
                    _coconut_match_temp_86 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("typ")  #482 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_85  #482 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_match_temp_86  #482 (line in Coconut source)
                    if not _coconut_match_kwargs:  #482 (line in Coconut source)
                        _coconut_match_check_14 = True  #482 (line in Coconut source)
            if _coconut_match_check_14:  #482 (line in Coconut source)
                x = _coconut_match_set_name_x  #482 (line in Coconut source)
                args = _coconut_match_set_name_args  #482 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #482 (line in Coconut source)

                return _coconut_tail_call_of(_convert_to_any)(x, args, typ)  #482 (line in Coconut source)

        if not _coconut_match_check_14:  #483 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #483 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("typ" in _coconut_match_kwargs)):  #483 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], bool):  #483 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #483 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #483 (line in Coconut source)
                    _coconut_match_temp_87 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("typ")  #483 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_match_temp_87  #483 (line in Coconut source)
                    if not _coconut_match_kwargs:  #483 (line in Coconut source)
                        _coconut_match_check_14 = True  #483 (line in Coconut source)
            if _coconut_match_check_14:  #483 (line in Coconut source)
                x = _coconut_match_set_name_x  #483 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #483 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #483 (line in Coconut source)
                if origin in (int, float, complex):  #487 (line in Coconut source)

                    return _coconut_tail_call_of(_mismatch)(x, typ)  #488 (line in Coconut source)
                else:  #487 (line in Coconut source)
                    _coconut_match_check_14 = False  #483 (line in Coconut source)

        if not _coconut_match_check_14:  #489 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #489 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #489 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], int):  #489 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #489 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #489 (line in Coconut source)
                    if not _coconut_match_kwargs:  #489 (line in Coconut source)
                        _coconut_match_check_14 = True  #489 (line in Coconut source)
            if _coconut_match_check_14:  #489 (line in Coconut source)
                x = _coconut_match_set_name_x  #489 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #489 (line in Coconut source)
                if _is_kind(origin, (float, _Fraction)):  #493 (line in Coconut source)

                    return _coconut_tail_call_of(origin)(x)  #493 (line in Coconut source)
                else:  #493 (line in Coconut source)
                    _coconut_match_check_14 = False  #489 (line in Coconut source)

        if not _coconut_match_check_14:  #495 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #495 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #495 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (int, float)):  #495 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #495 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #495 (line in Coconut source)
                    if not _coconut_match_kwargs:  #495 (line in Coconut source)
                        _coconut_match_check_14 = True  #495 (line in Coconut source)
            if _coconut_match_check_14:  #495 (line in Coconut source)
                x = _coconut_match_set_name_x  #495 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #495 (line in Coconut source)
                if _is_kind(origin, complex):  #499 (line in Coconut source)

                    return _coconut_tail_call_of(complex)(x)  #499 (line in Coconut source)
                else:  #499 (line in Coconut source)
                    _coconut_match_check_14 = False  #495 (line in Coconut source)

        if not _coconut_match_check_14:  #501 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #501 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("typ" in _coconut_match_kwargs)):  #501 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], int):  #501 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #501 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #501 (line in Coconut source)
                    _coconut_match_temp_88 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("typ")  #501 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_match_temp_88  #501 (line in Coconut source)
                    if not _coconut_match_kwargs:  #501 (line in Coconut source)
                        _coconut_match_check_14 = True  #501 (line in Coconut source)
            if _coconut_match_check_14:  #501 (line in Coconut source)
                x = _coconut_match_set_name_x  #501 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #501 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #501 (line in Coconut source)
                if _is_kind(origin, int) and origin not in (int, bool):  #505 (line in Coconut source)

                    try:  #507 (line in Coconut source)
                        return origin(x)  #508 (line in Coconut source)
                    except (ArithmeticError, ValueError):  #509 (line in Coconut source)
                        _mismatch(x, typ)  #510 (line in Coconut source)

                else:  #505 (line in Coconut source)
                    _coconut_match_check_14 = False  #501 (line in Coconut source)

        if not _coconut_match_check_14:  #512 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #512 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs):  #512 (line in Coconut source)
                if (  #512 (line in Coconut source)
                    (isinstance)(_coconut_match_args[0], list)) and (_coconut_match_args[1] == tuple):  #513 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #512 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_args[2]  #512 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_89, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_89, _coconut.list) or _coconut.isinstance(_coconut_match_temp_89, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_89) == 2):  #512 (line in Coconut source)
                        _coconut_match_set_name_elem = _coconut_match_temp_89[0]  #512 (line in Coconut source)
                        if _coconut_match_temp_89[1] == ...:  #512 (line in Coconut source)
                            if not _coconut_match_kwargs:  #512 (line in Coconut source)
                                _coconut_match_check_14 = True  #512 (line in Coconut source)
            if _coconut_match_check_14:  #512 (line in Coconut source)
                x = _coconut_match_set_name_x  #512 (line in Coconut source)
                elem = _coconut_match_set_name_elem  #512 (line in Coconut source)
                if _coconut_match_check_14 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_89, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_89, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_89, _coconut.str_like_types)):  #512 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _convert_to:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #512 (line in Coconut source)

                return tuple((_convert(y, elem) for y in x))  #517 (line in Coconut source)

        if not _coconut_match_check_14:  #518 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #518 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("x" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("typ" in _coconut_match_kwargs)):  #518 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #518 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #518 (line in Coconut source)
                    _coconut_match_temp_90 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #518 (line in Coconut source)
                    _coconut_match_temp_91 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("typ")  #518 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_90  #518 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_match_temp_91  #518 (line in Coconut source)
                    if not _coconut_match_kwargs:  #518 (line in Coconut source)
                        _coconut_match_check_14 = True  #518 (line in Coconut source)
            if _coconut_match_check_14:  #518 (line in Coconut source)
                x = _coconut_match_set_name_x  #518 (line in Coconut source)
                args = _coconut_match_set_name_args  #518 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #518 (line in Coconut source)
                if type(x) is tuple and args and args[-1] is not ...:  #518 (line in Coconut source)

                    if len(x) == len(args):  #519 (line in Coconut source)
                        return tuple(map(_convert, x, args))  #519 (line in Coconut source)
                    return _coconut_tail_call_of(_mismatch)(x, typ)  #519 (line in Coconut source)
                else:  #518 (line in Coconut source)
                    _coconut_match_check_14 = False  #518 (line in Coconut source)

        if not _coconut_match_check_14:  #520 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #520 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #520 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], list):  #520 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #520 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #520 (line in Coconut source)
                    _coconut_match_temp_92 = _coconut_match_args[2]  #520 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_92, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_92, _coconut.list) or _coconut.isinstance(_coconut_match_temp_92, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_92) == 1):  #520 (line in Coconut source)
                        _coconut_match_set_name_elem = _coconut_match_temp_92[0]  #520 (line in Coconut source)
                        if not _coconut_match_kwargs:  #520 (line in Coconut source)
                            _coconut_match_check_14 = True  #520 (line in Coconut source)
            if _coconut_match_check_14:  #520 (line in Coconut source)
                x = _coconut_match_set_name_x  #520 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #520 (line in Coconut source)
                elem = _coconut_match_set_name_elem  #520 (line in Coconut source)
                if _is_kind(list, origin):  #524 (line in Coconut source)
                    if _coconut_match_check_14 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_92, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_92, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_92, _coconut.str_like_types)):  #520 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _convert_to:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #520 (line in Coconut source)

                    return [_convert(y, elem) for y in x]  #525 (line in Coconut source)

                else:  #524 (line in Coconut source)
                    _coconut_match_check_14 = False  #520 (line in Coconut source)

        if not _coconut_match_check_14:  #527 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #527 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #527 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (_ListedDict, _ListedSet)):  #527 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #527 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #527 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[2]  #527 (line in Coconut source)
                    if not _coconut_match_kwargs:  #527 (line in Coconut source)
                        _coconut_match_check_14 = True  #527 (line in Coconut source)
            if _coconut_match_check_14:  #527 (line in Coconut source)
                x = _coconut_match_set_name_x  #527 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #527 (line in Coconut source)
                args = _coconut_match_set_name_args  #527 (line in Coconut source)
                if _is_kind(origin, _Set):  #531 (line in Coconut source)

                    return _coconut_tail_call_of(((frozenset if origin is frozenset else ident)))(  #534 (line in Coconut source)
                        {_convert(y, elem) for y in x.listed for elem in args or (None,)})  #533 (line in Coconut source)
                else:  #531 (line in Coconut source)
                    _coconut_match_check_14 = False  #527 (line in Coconut source)

        if not _coconut_match_check_14:  #536 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #536 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #536 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], dict):  #536 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #536 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #536 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[2]  #536 (line in Coconut source)
                    if not _coconut_match_kwargs:  #536 (line in Coconut source)
                        _coconut_match_check_14 = True  #536 (line in Coconut source)
            if _coconut_match_check_14:  #536 (line in Coconut source)
                x = _coconut_match_set_name_x  #536 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #536 (line in Coconut source)
                args = _coconut_match_set_name_args  #536 (line in Coconut source)
                if _is_kind(origin, _Mapping):  #536 (line in Coconut source)

                    _coconut_where_key_0, _coconut_where_value_0 = args or (None, None)  #538 (line in Coconut source)
                    return _coconut_tail_call_of(((frozendict if origin is frozendict else ident)))({_convert(k, _coconut_where_key_0): _convert(v, _coconut_where_value_0) for k, v in x.items()})  #537 (line in Coconut source)

                else:  #536 (line in Coconut source)
                    _coconut_match_check_14 = False  #536 (line in Coconut source)

        if not _coconut_match_check_14:  #539 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #539 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #539 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #539 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #539 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[2]  #539 (line in Coconut source)
                if not _coconut_match_kwargs:  #539 (line in Coconut source)
                    _coconut_match_check_14 = True  #539 (line in Coconut source)
            if _coconut_match_check_14:  #539 (line in Coconut source)
                x = _coconut_match_set_name_x  #539 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #539 (line in Coconut source)
                args = _coconut_match_set_name_args  #539 (line in Coconut source)
                if (hasattr)(x, "_fields") and _is_kind(type(x), origin):  #539 (line in Coconut source)

                    return _coconut_tail_call_of(type(x))(  #540 (line in Coconut source)
                        *map(_convert, tuple.__iter__(x), _types_of_fields(type(x), args, origin)))  #541 (line in Coconut source)
                else:  #539 (line in Coconut source)
                    _coconut_match_check_14 = False  #539 (line in Coconut source)

        if not _coconut_match_check_14:  #543 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #543 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("typ" in _coconut_match_kwargs)):  #543 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #543 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("typ")  #543 (line in Coconut source)
                if (isinstance)(_coconut_match_args[1], type):  #543 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #543 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_match_temp_93  #543 (line in Coconut source)
                    if not _coconut_match_kwargs:  #543 (line in Coconut source)
                        _coconut_match_check_14 = True  #543 (line in Coconut source)
            if _coconut_match_check_14:  #543 (line in Coconut source)
                x = _coconut_match_set_name_x  #543 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #543 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #543 (line in Coconut source)
                if not getattr(origin, "_is_protocol", False):  #547 (line in Coconut source)

                    if (isinstance)(x, origin):  #549 (line in Coconut source)
                        return x  #549 (line in Coconut source)
                    return _coconut_tail_call_of(_mismatch)(x, typ)  #549 (line in Coconut source)

                else:  #547 (line in Coconut source)
                    _coconut_match_check_14 = False  #543 (line in Coconut source)

        if not _coconut_match_check_14:  #551 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #551 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs):  #551 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #551 (line in Coconut source)
                if not _coconut_match_kwargs:  #551 (line in Coconut source)
                    _coconut_match_check_14 = True  #551 (line in Coconut source)
            if _coconut_match_check_14:  #551 (line in Coconut source)
                x = _coconut_match_set_name_x  #551 (line in Coconut source)

                return _coconut_tail_call_of(_plain)(x)  #551 (line in Coconut source)



        if _coconut_match_check_14 is False:  #462 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _convert_to:', _coconut_match_args, _coconut_match_kwargs)  #462 (line in Coconut source)




def _convert_to_any(x: T.Any, types: T.Tuple[T.Any, ...], typ: T.Any) -> T.Any:  #554 (line in Coconut source)
    """What was read as x, as the type of a union that needs no conversion, or else as the first that fits."""  #555 (line in Coconut source)
    converted = [r.result for r in (safe_call(_convert, x, tp) for tp in types) if r]  #556 (line in Coconut source)
    if not converted:  #557 (line in Coconut source)
        _mismatch(x, typ)  #558 (line in Coconut source)
    return next((y for y in converted if type(y) is type(x) and y == x), converted[0])  #559 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_convert_to_any)  #554 (line in Coconut source)


def _types_of_fields(  #562 (line in Coconut source)
    cls: T.Any,  #563 (line in Coconut source)
    args: T.Tuple[T.Any, ...],  #564 (line in Coconut source)
    owner: T.Any  #565 (line in Coconut source)
    ) -> T.Tuple[T.Any, ...]:  #566 (line in Coconut source)
    """The types of cls's fields, or None for each if its annotations can't be resolved (as for a local type)."""  #567 (line in Coconut source)
    types = safe_call(field_types, cls, args, owner).result_or(None)  #568 (line in Coconut source)
    return (None,) * len(cls._fields) if types is None else tuple(types.values())  #569 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_types_of_fields)  #562 (line in Coconut source)


if TYPE_CHECKING:  #572 (line in Coconut source)
    @_coconut_tco  #572 (line in Coconut source)
    def _reads_as(typ: T.Any, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #572 (line in Coconut source)
        """reads, for a type that might have a Read instance: its own __readsPrec__(d, s)."""  #572 (line in Coconut source)

        _coconut_case_typ_4 = typ  #575 (line in Coconut source)
        if _coconut_case_typ_4 is not None and (defines)(unalias(_coconut_case_typ_4), "__readsPrec__"):  #577 (line in Coconut source)
            return method(unalias(_coconut_case_typ_4), "__readsPrec__")(0, s)  #578 (line in Coconut source)
        return _reads_prec(0, s)  #579 (line in Coconut source)


else:  #572 (line in Coconut source)
    @_coconut_tco  #572 (line in Coconut source)
    @_coconut_match_params('0 typ, s', {"typ": 'T.Any', "s": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #573 (line in Coconut source)
    def _reads_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #572 (line in Coconut source)
        """reads, for a type that might have a Read instance: its own __readsPrec__(d, s)."""  #572 (line in Coconut source)

        _coconut_match_check_15 = False  # type: _coconut.bool  #572 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #572 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #572 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #572 (line in Coconut source)
        if not _coconut_match_check_15:  #575 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #575 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("typ" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #575 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("typ")  #575 (line in Coconut source)
                _coconut_match_temp_95 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #575 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_match_temp_94  #575 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_95  #575 (line in Coconut source)
                if not _coconut_match_kwargs:  #575 (line in Coconut source)
                    _coconut_match_check_15 = True  #575 (line in Coconut source)
            if _coconut_match_check_15:  #575 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #575 (line in Coconut source)
                s = _coconut_match_set_name_s  #575 (line in Coconut source)
                if typ is not None and (defines)(unalias(typ), "__readsPrec__"):  #577 (line in Coconut source)

                    return _coconut_tail_call_of(method(unalias(typ), "__readsPrec__"))(0, s)  #578 (line in Coconut source)
                else:  #577 (line in Coconut source)
                    _coconut_match_check_15 = False  #575 (line in Coconut source)

        if not _coconut_match_check_15:  #579 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #579 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #579 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #579 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_96  #579 (line in Coconut source)
                if not _coconut_match_kwargs:  #579 (line in Coconut source)
                    _coconut_match_check_15 = True  #579 (line in Coconut source)
            if _coconut_match_check_15:  #579 (line in Coconut source)
                s = _coconut_match_set_name_s  #579 (line in Coconut source)

                return _coconut_tail_call_of(_reads_prec)(0, s)  #579 (line in Coconut source)



        if _coconut_match_check_15 is False:  #572 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _reads_as:', _coconut_match_args, _coconut_match_kwargs)  #572 (line in Coconut source)




if TYPE_CHECKING:  #582 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #582 (line in Coconut source)
    @_coconut.typing.overload  #582 (line in Coconut source)
    @_coconut_tco  #582 (line in Coconut source)
    def read(s: str) -> T.Any:  #582 (line in Coconut source)
        """
    read :: Read a => String -> a
    -- read(s) parses s as Haskell syntax (see Read); read(s, T) also
    --  checks that the result is a T, converting the numbers and containers
    --  in it if necessary (e.g. read("1", float) == 1.0, and read("Just [1]",
    --  Maybe[T.List[float]]) == Just([1.0])). A type can read itself, with a static
    --  method __readsPrec__(d, s) that's a ReadS.
    """  #582 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #582 (line in Coconut source)
    @_coconut.typing.overload  #582 (line in Coconut source)
    @_coconut_tco  #582 (line in Coconut source)
    def read(s: str, typ: TypeForm[_coconut_typevar_A_2]) -> _coconut_typevar_A_2:  #582 (line in Coconut source)
        """
    read :: Read a => String -> a
    -- read(s) parses s as Haskell syntax (see Read); read(s, T) also
    --  checks that the result is a T, converting the numbers and containers
    --  in it if necessary (e.g. read("1", float) == 1.0, and read("Just [1]",
    --  Maybe[T.List[float]]) == Just([1.0])). A type can read itself, with a static
    --  method __readsPrec__(d, s) that's a ReadS.
    """  #582 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #582 (line in Coconut source)
    @_coconut_tco  #582 (line in Coconut source)
    def read(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #582 (line in Coconut source)
        """
    read :: Read a => String -> a
    -- read(s) parses s as Haskell syntax (see Read); read(s, T) also
    --  checks that the result is a T, converting the numbers and containers
    --  in it if necessary (e.g. read("1", float) == 1.0, and read("Just [1]",
    --  Maybe[T.List[float]]) == Just([1.0])). A type can read itself, with a static
    --  method __readsPrec__(d, s) that's a ReadS.
    """  #582 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #582 (line in Coconut source)
else:  #582 (line in Coconut source)
    @_coconut_tco  #582 (line in Coconut source)
    @_coconut_match_params('0 s, typ=None')  #590 (line in Coconut source)
    def read(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #582 (line in Coconut source)
        """
    read :: Read a => String -> a
    -- read(s) parses s as Haskell syntax (see Read); read(s, T) also
    --  checks that the result is a T, converting the numbers and containers
    --  in it if necessary (e.g. read("1", float) == 1.0, and read("Just [1]",
    --  Maybe[T.List[float]]) == Just([1.0])). A type can read itself, with a static
    --  method __readsPrec__(d, s) that's a ReadS.
    """  #582 (line in Coconut source)

        _coconut_match_check_16 = False  # type: _coconut.bool  #582 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #582 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #582 (line in Coconut source)
        if not _coconut_match_check_16:  #593 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "typ" in _coconut_match_kwargs)):  #593 (line in Coconut source)
                _coconut_match_temp_97 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #593 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ") if "typ" in _coconut_match_kwargs else _coconut_sentinel  #593 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_97  #593 (line in Coconut source)
                if _coconut_match_temp_98 is _coconut_sentinel:  #593 (line in Coconut source)
                    _coconut_match_temp_98 = None  #593 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_match_temp_98  #593 (line in Coconut source)
                if not _coconut_match_kwargs:  #593 (line in Coconut source)
                    _coconut_match_check_16 = True  #593 (line in Coconut source)
            if _coconut_match_check_16:  #593 (line in Coconut source)
                s = _coconut_match_set_name_s  #593 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #593 (line in Coconut source)

                _coconut_case_match_to_0 = [x for x, t in _reads_as(typ, s) if lex(t) == [("", ""),]]  #594 (line in Coconut source)
                _coconut_case_match_check_0 = False  # type: _coconut.bool  #595 (line in Coconut source)
                if TYPE_CHECKING:  #595 (line in Coconut source)
                    _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #595 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #595 (line in Coconut source)
                    x = _coconut_sentinel  #595 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #595 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_case_match_to_0[0]  #595 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #595 (line in Coconut source)
                if _coconut_case_match_check_0:  #595 (line in Coconut source)
                    x = _coconut_match_set_name_x  #595 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #595 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [x]:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #595 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #595 (line in Coconut source)
                    return _coconut_tail_call_of(_convert)(x, typ)  #596 (line in Coconut source)
                if _coconut_case_match_check_0 is False:  #597 (line in Coconut source)
                    if TYPE_CHECKING:  #597 (line in Coconut source)
                        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #597 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #597 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #597 (line in Coconut source)
                    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #597 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case []:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #597 (line in Coconut source)
                    if _coconut_case_match_check_0 is True:  #597 (line in Coconut source)
                        raise ValueError("Prelude.read: no parse")  #598 (line in Coconut source)
                if _coconut_case_match_check_0 is False:  #599 (line in Coconut source)
                    if TYPE_CHECKING:  #599 (line in Coconut source)
                        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #599 (line in Coconut source)
                    several = _coconut_case_match_to_0  #599 (line in Coconut source)
                    return _coconut_tail_call_of(_only)([  #600 (line in Coconut source)
                            r.result  #602 (line in Coconut source)
                            for r in (safe_call(_convert, x, typ) for x in several)  #603 (line in Coconut source)
                            if r])  #604 (line in Coconut source)



        if _coconut_match_check_16 is False:  #582 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def read[A]:', _coconut_match_args, _coconut_match_kwargs)  #582 (line in Coconut source)




def _only(xs: T.List[T.Any]) -> T.Any:  #609 (line in Coconut source)
    """The one of several parses that's of the type that was asked for."""  #610 (line in Coconut source)
    if len(xs) != 1:  #611 (line in Coconut source)
        raise ValueError("Prelude.read: ambiguous parse")  #612 (line in Coconut source)
    return xs[0]  #613 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_only)  #609 (line in Coconut source)


__all__ = [  #616 (line in Coconut source)
    "Read",  #617 (line in Coconut source)
    "ReadS",  #618 (line in Coconut source)
    "lexDigits",  #619 (line in Coconut source)
    "readLitChar",  #620 (line in Coconut source)
    "lexLitChar",  #621 (line in Coconut source)
    "lex",  #622 (line in Coconut source)
    "readsPrec",  #623 (line in Coconut source)
    "reads",  #624 (line in Coconut source)
    "readParen",  #625 (line in Coconut source)
    "readList",  #626 (line in Coconut source)
    "read"]  #627 (line in Coconut source)
