#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x195b0e55

# Compiled with Coconut version 3.4.0-post_dev133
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
    _coconut_header_info = ('3.4.0-post_dev133', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
from collections.abc import Mapping as _Mapping  #6 (line in Coconut source)
from collections.abc import Set as _Set  #6 (line in Coconut source)
from fractions import Fraction as _Fraction  #7 (line in Coconut source)

from prelude.base.instances import defines  #9 (line in Coconut source)
from prelude.base.instances import method  #9 (line in Coconut source)
from prelude.base.deriving import _constructors_named  #10 (line in Coconut source)
from prelude.base.deriving import Read  #10 (line in Coconut source)
from prelude.base.deriving import readable_infix_constructors  #10 (line in Coconut source)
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
            raise _coconut_FunctionMatchError('case def _lex_exp', _coconut_match_args, _coconut_match_kwargs)  #50 (line in Coconut source)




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
    @_coconut_match_params('0 s', {"s": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'})  #63 (line in Coconut source)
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
            raise _coconut_FunctionMatchError('case def _lex_frac_exp', _coconut_match_args, _coconut_match_kwargs)  #63 (line in Coconut source)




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
        if _coconut.bool():  #115 (line in Coconut source)
            _coconut_case_esc_0 = _coconut_sentinel  #113 (line in Coconut source)
            if _coconut_case_esc_0[:1] in _simple_escapes and _coconut_case_esc_0[:1]:  #115 (line in Coconut source)
                return [(_simple_escapes[_coconut_case_esc_0[0]], _coconut_case_esc_0[1:]),]  #115 (line in Coconut source)
        _coconut_case_item_2 = s  #117 (line in Coconut source)
        if _coconut.bool():  #119 (line in Coconut source)
            _coconut_case_esc_1 = _coconut_sentinel  #117 (line in Coconut source)
            if _coconut_case_esc_1[:1] and "@" <= _coconut_case_esc_1[0] <= "_":  #119 (line in Coconut source)
                return [(chr(ord(_coconut_case_esc_1[0]) - 64), _coconut_case_esc_1[1:]),]  #120 (line in Coconut source)
        _coconut_case_item_3 = s  #121 (line in Coconut source)
        if _coconut.bool():  #121 (line in Coconut source)
            _coconut_case_esc_2 = _coconut_sentinel  #121 (line in Coconut source)
            if _coconut_case_esc_2[:1].isdigit():  #121 (line in Coconut source)
                return _char_in_base(10, "0123456789", _coconut_case_esc_2)  #121 (line in Coconut source)
        _coconut_case_item_4 = s  #122 (line in Coconut source)
        if _coconut.bool():  #122 (line in Coconut source)
            _coconut_case_esc_3 = _coconut_sentinel  #122 (line in Coconut source)
            return _char_in_base(16, "0123456789abcdefABCDEF", _coconut_case_esc_3)  #122 (line in Coconut source)
        _coconut_case_item_5 = s  #123 (line in Coconut source)
        if _coconut.bool():  #123 (line in Coconut source)
            _coconut_case_esc_4 = _coconut_sentinel  #123 (line in Coconut source)
            return _char_in_base(8, "01234567", _coconut_case_esc_4)  #123 (line in Coconut source)
        _coconut_case_item_6 = s  #124 (line in Coconut source)
        if _coconut.bool():  #127 (line in Coconut source)
            _coconut_case_esc_5 = _coconut_sentinel  #124 (line in Coconut source)
            return [(_ascii_codes[name], _coconut_case_esc_5[len(name):])  #127 (line in Coconut source)
                for name in _ascii_by_length  #128 (line in Coconut source)
                if _coconut_case_esc_5.startswith(name)  #129 (line in Coconut source)
                ][  #130 (line in Coconut source)
                :1]  #131 (line in Coconut source)
        return [(s[0], s[1:]),]  #133 (line in Coconut source)


else:  #104 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    @_coconut_match_params('0 s', {"s": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'})  #104 (line in Coconut source)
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
                if esc[:1] in _simple_escapes and esc[:1]:  #115 (line in Coconut source)

                    return [(_simple_escapes[esc[0]], esc[1:]),]  #116 (line in Coconut source)
                else:  #115 (line in Coconut source)
                    _coconut_match_check_2 = False  #113 (line in Coconut source)

        if not _coconut_match_check_2:  #117 (line in Coconut source)
            if _coconut_match_args_len == 1:  #117 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 2) and (_coconut_match_args[0].startswith("\\^")):  #117 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0][2:]  #117 (line in Coconut source)
                    _coconut_match_set_name_esc = _coconut_match_temp_5  #117 (line in Coconut source)
                    if not _coconut_match_kwargs:  #117 (line in Coconut source)
                        _coconut_match_check_2 = True  #117 (line in Coconut source)
            if _coconut_match_check_2:  #117 (line in Coconut source)
                esc = _coconut_match_set_name_esc  #117 (line in Coconut source)
                if esc[:1] and "@" <= esc[0] <= "_":  #119 (line in Coconut source)

                    return [(chr(ord(esc[0]) - 64), esc[1:]),]  #120 (line in Coconut source)
                else:  #119 (line in Coconut source)
                    _coconut_match_check_2 = False  #117 (line in Coconut source)

        if not _coconut_match_check_2:  #121 (line in Coconut source)
            if _coconut_match_args_len == 1:  #121 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("\\")):  #121 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0][1:]  #121 (line in Coconut source)
                    _coconut_match_set_name_esc = _coconut_match_temp_6  #121 (line in Coconut source)
                    if not _coconut_match_kwargs:  #121 (line in Coconut source)
                        _coconut_match_check_2 = True  #121 (line in Coconut source)
            if _coconut_match_check_2:  #121 (line in Coconut source)
                esc = _coconut_match_set_name_esc  #121 (line in Coconut source)
                if esc[:1].isdigit():  #121 (line in Coconut source)

                    return _coconut_tail_call_of(_char_in_base)(10, "0123456789", esc)  #121 (line in Coconut source)
                else:  #121 (line in Coconut source)
                    _coconut_match_check_2 = False  #121 (line in Coconut source)

        if not _coconut_match_check_2:  #122 (line in Coconut source)
            if _coconut_match_args_len == 1:  #122 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 2) and (_coconut_match_args[0].startswith("\\x")):  #122 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0][2:]  #122 (line in Coconut source)
                    _coconut_match_set_name_esc = _coconut_match_temp_7  #122 (line in Coconut source)
                    if not _coconut_match_kwargs:  #122 (line in Coconut source)
                        _coconut_match_check_2 = True  #122 (line in Coconut source)
            if _coconut_match_check_2:  #122 (line in Coconut source)
                esc = _coconut_match_set_name_esc  #122 (line in Coconut source)

                return _coconut_tail_call_of(_char_in_base)(16, "0123456789abcdefABCDEF", esc)  #122 (line in Coconut source)

        if not _coconut_match_check_2:  #123 (line in Coconut source)
            if _coconut_match_args_len == 1:  #123 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 2) and (_coconut_match_args[0].startswith("\\o")):  #123 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0][2:]  #123 (line in Coconut source)
                    _coconut_match_set_name_esc = _coconut_match_temp_8  #123 (line in Coconut source)
                    if not _coconut_match_kwargs:  #123 (line in Coconut source)
                        _coconut_match_check_2 = True  #123 (line in Coconut source)
            if _coconut_match_check_2:  #123 (line in Coconut source)
                esc = _coconut_match_set_name_esc  #123 (line in Coconut source)

                return _coconut_tail_call_of(_char_in_base)(8, "01234567", esc)  #123 (line in Coconut source)

        if not _coconut_match_check_2:  #124 (line in Coconut source)
            if _coconut_match_args_len == 1:  #124 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0]  #124 (line in Coconut source)
                    .startswith("\\")):  #129 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0][1:]  #124 (line in Coconut source)
                    _coconut_match_set_name_esc = _coconut_match_temp_9  #124 (line in Coconut source)
                    if not _coconut_match_kwargs:  #124 (line in Coconut source)
                        _coconut_match_check_2 = True  #124 (line in Coconut source)
            if _coconut_match_check_2:  #124 (line in Coconut source)
                esc = _coconut_match_set_name_esc  #124 (line in Coconut source)

                return [(_ascii_codes[name], esc[len(name):])  #127 (line in Coconut source)
                    for name in _ascii_by_length  #128 (line in Coconut source)
                    if esc.startswith(name)  #129 (line in Coconut source)
                    ][  #130 (line in Coconut source)
                    :1]  #131 (line in Coconut source)

        if not _coconut_match_check_2:  #133 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #133 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #133 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_10  #133 (line in Coconut source)
                if not _coconut_match_kwargs:  #133 (line in Coconut source)
                    _coconut_match_check_2 = True  #133 (line in Coconut source)
            if _coconut_match_check_2:  #133 (line in Coconut source)
                s = _coconut_match_set_name_s  #133 (line in Coconut source)

                return [(s[0], s[1:]),]  #133 (line in Coconut source)



        if _coconut_match_check_2 is False:  #104 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def readLitChar', _coconut_match_args, _coconut_match_kwargs)  #104 (line in Coconut source)




def lexLitChar(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #136 (line in Coconut source)
    """
    import Data.Char
    lexLitChar :: ReadS String
    -- like readLitChar, but returns the unprocessed text of the character
    """  #141 (line in Coconut source)
    return [(s[:len(s) - len(rest)], rest) for _, rest in readLitChar(s)]  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lexLitChar)  #136 (line in Coconut source)


if TYPE_CHECKING:  #145 (line in Coconut source)
    @_coconut_tco  #145 (line in Coconut source)
    def _read_string_body(acc: T.Tuple[str, ...], rest: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #145 (line in Coconut source)
        """Read the rest of a string literal after its opening quote, after the characters in acc."""  #145 (line in Coconut source)

        if rest == "":  #148 (line in Coconut source)
            return []  #148 (line in Coconut source)
        _coconut_case_item_7 = rest  #149 (line in Coconut source)
        if _coconut.bool():  #149 (line in Coconut source)
            _coconut_case_rest_0 = _coconut_sentinel  #149 (line in Coconut source)
            return [("".join(acc), _coconut_case_rest_0),]  #149 (line in Coconut source)
        _coconut_case_item_8 = rest  #150 (line in Coconut source)
        if _coconut.bool():  #150 (line in Coconut source)
            _coconut_case_rest_1 = _coconut_sentinel  #150 (line in Coconut source)
            return _read_string_body(acc, _coconut_case_rest_1)  #150 (line in Coconut source)
        # a string gap: backslash, whitespace, backslash
        _coconut_case_item_9 = rest  #152 (line in Coconut source)
        if _coconut.bool():  #152 (line in Coconut source)
            gap = _coconut_sentinel  #152 (line in Coconut source)
            if gap[:1].isspace():  #152 (line in Coconut source)
                gap_end = gap.find("\\")  #153 (line in Coconut source)
                return _read_string_body(acc, gap[gap_end + 1:]) if gap_end >= 0 else []  #154 (line in Coconut source)
        if readLitChar(rest):  #155 (line in Coconut source)
            [(c, after)] = readLitChar(rest)  #156 (line in Coconut source)
            return _read_string_body(acc + (c,), after)  #157 (line in Coconut source)
        return []  #158 (line in Coconut source)


#: the digits of each base that a number literal can be written in
else:  #145 (line in Coconut source)
    @_coconut_tco  #145 (line in Coconut source)
    @_coconut_match_params('0 acc, rest', {"acc": 'T.Tuple[str, ...]', "rest": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'})  #145 (line in Coconut source)
    def _read_string_body(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #145 (line in Coconut source)
        """Read the rest of a string literal after its opening quote, after the characters in acc."""  #145 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #145 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #145 (line in Coconut source)
        while True:  #145 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #145 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #145 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #145 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #145 (line in Coconut source)
            if not _coconut_match_check_3:  #148 (line in Coconut source)
                if _coconut_match_args_len == 2:  #148 (line in Coconut source)
                    if _coconut_match_args[1] == "":  #148 (line in Coconut source)
                        if not _coconut_match_kwargs:  #148 (line in Coconut source)
                            _coconut_match_check_3 = True  #148 (line in Coconut source)
                if _coconut_match_check_3:  #148 (line in Coconut source)

                    return []  #148 (line in Coconut source)

            if not _coconut_match_check_3:  #149 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs):  #149 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith('"')):  #149 (line in Coconut source)
                        _coconut_match_set_name_acc = _coconut_match_args[0]  #149 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_args[1][1:]  #149 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_11  #149 (line in Coconut source)
                        if not _coconut_match_kwargs:  #149 (line in Coconut source)
                            _coconut_match_check_3 = True  #149 (line in Coconut source)
                if _coconut_match_check_3:  #149 (line in Coconut source)
                    acc = _coconut_match_set_name_acc  #149 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #149 (line in Coconut source)

                    return [("".join(acc), rest),]  #149 (line in Coconut source)

            if not _coconut_match_check_3:  #150 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs):  #150 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 2) and (_coconut_match_args[1].startswith("\\&")):  #150 (line in Coconut source)
                        _coconut_match_set_name_acc = _coconut_match_args[0]  #150 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_args[1][2:]  #150 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_12  #150 (line in Coconut source)
                        if not _coconut_match_kwargs:  #150 (line in Coconut source)
                            _coconut_match_check_3 = True  #150 (line in Coconut source)
                if _coconut_match_check_3:  #150 (line in Coconut source)
                    acc = _coconut_match_set_name_acc  #150 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #150 (line in Coconut source)

                    try:  #150 (line in Coconut source)
                        _coconut_tre_check_0 = _read_string_body is _coconut_recursive_func_0  #150 (line in Coconut source)
                    except _coconut.NameError:  #150 (line in Coconut source)
                        _coconut_tre_check_0 = False  #150 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #150 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(acc, rest)  #150 (line in Coconut source)
                        continue  #150 (line in Coconut source)
                    else:  #150 (line in Coconut source)
                        return _coconut_tail_call_of(_read_string_body)(acc, rest)  #150 (line in Coconut source)



            if not _coconut_match_check_3:  #152 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs):  #152 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith("\\")):  #152 (line in Coconut source)
                        _coconut_match_set_name_acc = _coconut_match_args[0]  #152 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_args[1][1:]  #152 (line in Coconut source)
                        _coconut_match_set_name_gap = _coconut_match_temp_13  #152 (line in Coconut source)
                        if not _coconut_match_kwargs:  #152 (line in Coconut source)
                            _coconut_match_check_3 = True  #152 (line in Coconut source)
                if _coconut_match_check_3:  #152 (line in Coconut source)
                    acc = _coconut_match_set_name_acc  #152 (line in Coconut source)
                    gap = _coconut_match_set_name_gap  #152 (line in Coconut source)
                    if gap[:1].isspace():  #152 (line in Coconut source)

                        gap_end = gap.find("\\")  #153 (line in Coconut source)
                        if gap_end >= 0:  #154 (line in Coconut source)
                            try:  #154 (line in Coconut source)
                                _coconut_tre_check_0 = _read_string_body is _coconut_recursive_func_0  #154 (line in Coconut source)
                            except _coconut.NameError:  #154 (line in Coconut source)
                                _coconut_tre_check_0 = False  #154 (line in Coconut source)
                            if not TYPE_CHECKING and _coconut_tre_check_0:  #154 (line in Coconut source)
                                (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(acc, gap[gap_end + 1:])  #154 (line in Coconut source)
                                continue  #154 (line in Coconut source)
                            else:  #154 (line in Coconut source)
                                return _coconut_tail_call_of(_read_string_body)(acc, gap[gap_end + 1:])  #154 (line in Coconut source)
                        return []  #154 (line in Coconut source)
                    else:  #152 (line in Coconut source)
                        _coconut_match_check_3 = False  #152 (line in Coconut source)

            if not _coconut_match_check_3:  #155 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #155 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("rest" in _coconut_match_kwargs)):  #155 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("acc")  #155 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rest")  #155 (line in Coconut source)
                    _coconut_match_set_name_acc = _coconut_match_temp_14  #155 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_15  #155 (line in Coconut source)
                    if not _coconut_match_kwargs:  #155 (line in Coconut source)
                        _coconut_match_check_3 = True  #155 (line in Coconut source)
                if _coconut_match_check_3:  #155 (line in Coconut source)
                    acc = _coconut_match_set_name_acc  #155 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #155 (line in Coconut source)
                    if readLitChar(rest):  #155 (line in Coconut source)

                        [(c, after)] = readLitChar(rest)  #156 (line in Coconut source)
                        try:  #157 (line in Coconut source)
                            _coconut_tre_check_0 = _read_string_body is _coconut_recursive_func_0  #157 (line in Coconut source)
                        except _coconut.NameError:  #157 (line in Coconut source)
                            _coconut_tre_check_0 = False  #157 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #157 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(acc + (c,), after)  #157 (line in Coconut source)
                            continue  #157 (line in Coconut source)
                        else:  #157 (line in Coconut source)
                            return _coconut_tail_call_of(_read_string_body)(acc + (c,), after)  #157 (line in Coconut source)

                    else:  #155 (line in Coconut source)
                        _coconut_match_check_3 = False  #155 (line in Coconut source)

            if not _coconut_match_check_3:  #158 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #158 (line in Coconut source)
                if _coconut_match_args_len == 2:  #158 (line in Coconut source)
                    if not _coconut_match_kwargs:  #158 (line in Coconut source)
                        _coconut_match_check_3 = True  #158 (line in Coconut source)
                if _coconut_match_check_3:  #158 (line in Coconut source)

                    return []  #158 (line in Coconut source)




            if _coconut_match_check_3 is False:  #145 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _read_string_body', _coconut_match_args, _coconut_match_kwargs)  #145 (line in Coconut source)
            return None  #145 (line in Coconut source)

    _coconut_recursive_func_0 = _read_string_body  #145 (line in Coconut source)



_base_digits: T.Dict[str, str] = {  #162 (line in Coconut source)
    "x": "0123456789abcdefABCDEF", "o": "01234567", "b": "01"}  #163 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #162 (line in Coconut source)


if TYPE_CHECKING:  #167 (line in Coconut source)
    @_coconut_tco  #167 (line in Coconut source)
    def lex(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #167 (line in Coconut source)
        """
    lex :: ReadS String
    -- lex reads a single Haskell token from the beginning of a string,
    --  skipping leading whitespace, as in the Haskell Report
    """  #167 (line in Coconut source)

        if s[:1].isspace():  #174 (line in Coconut source)
            return lex(s.lstrip())  #174 (line in Coconut source)
        if s == "":  #175 (line in Coconut source)
            return [("", ""),]  #175 (line in Coconut source)
        _coconut_case_item_10 = s  #176 (line in Coconut source)
        if _coconut.bool():  #177 (line in Coconut source)
            _coconut_case_rest_2 = _coconut_sentinel  #176 (line in Coconut source)
            return [("'" + ch + "'", t[1:])  #177 (line in Coconut source)
                for ch, t in lexLitChar(_coconut_case_rest_2)  #178 (line in Coconut source)
                if ch != "'" and t[:1] == "'"]  #179 (line in Coconut source)
        _coconut_case_item_11 = s  #181 (line in Coconut source)
        if _coconut.bool():  #182 (line in Coconut source)
            _coconut_case_rest_3 = _coconut_sentinel  #181 (line in Coconut source)
            return [('"' + _coconut_case_rest_3[:len(_coconut_case_rest_3) - len(t)], t) for _, t in _read_string_body((), _coconut_case_rest_3)]  #182 (line in Coconut source)
        if s[0] in _single_chars:  #184 (line in Coconut source)
            return [(s[0], s[1:]),]  #184 (line in Coconut source)
        _coconut_case_s_0 = _coconut_sentinel  #185 (line in Coconut source)
        if _coconut_case_s_0[0] in _symbol_chars:  #185 (line in Coconut source)
            return [_span(lambda x: x in _symbol_chars, _coconut_case_s_0),]  #185 (line in Coconut source)
        _coconut_case_s_1 = _coconut_sentinel  #186 (line in Coconut source)
        if _coconut_case_s_1[0].isalpha():  #186 (line in Coconut source)
            return [_span(_is_id_char, _coconut_case_s_1),]  #186 (line in Coconut source)
        _coconut_case_item_12 = s  #187 (line in Coconut source)
        if _coconut.bool():  #189 (line in Coconut source)
            based = _coconut_sentinel  #187 (line in Coconut source)
            if based[:1].lower() in _base_digits and based[1:2] and based[1] in _base_digits[based[0].lower()]:  #189 (line in Coconut source)
                _coconut_where_ds_2, _coconut_where_rest_2 = _span(lambda x: x in _base_digits[based[0].lower()], based[1:])  #194 (line in Coconut source)
                return [("0" + based[0] + _coconut_where_ds_2, _coconut_where_rest_2),]  #193 (line in Coconut source)

        _coconut_case_s_2 = _coconut_sentinel  #195 (line in Coconut source)
        if _coconut_case_s_2[0].isdigit():  #195 (line in Coconut source)
            _coconut_where_ds_3, _coconut_where_t_0 = _span(((lambda _coconut_obj: _coconut_obj.isdigit()) if TYPE_CHECKING else _coconut.operator.methodcaller("isdigit")), _coconut_case_s_2)  #197 (line in Coconut source)
            return [(_coconut_where_ds_3 + fe, u) for fe, u in _lex_frac_exp(_coconut_where_t_0)]  #196 (line in Coconut source)

        return []  #198 (line in Coconut source)


# Parsing:


else:  #167 (line in Coconut source)
    @_coconut_tco  #167 (line in Coconut source)
    @_coconut_match_params('0 s', {"s": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'})  #167 (line in Coconut source)
    def lex(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #167 (line in Coconut source)
        """
    lex :: ReadS String
    -- lex reads a single Haskell token from the beginning of a string,
    --  skipping leading whitespace, as in the Haskell Report
    """  #167 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #167 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #167 (line in Coconut source)
        while True:  #167 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #167 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #167 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #167 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #167 (line in Coconut source)
            if not _coconut_match_check_4:  #174 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #174 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #174 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #174 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_16  #174 (line in Coconut source)
                    if not _coconut_match_kwargs:  #174 (line in Coconut source)
                        _coconut_match_check_4 = True  #174 (line in Coconut source)
                if _coconut_match_check_4:  #174 (line in Coconut source)
                    s = _coconut_match_set_name_s  #174 (line in Coconut source)
                    if s[:1].isspace():  #174 (line in Coconut source)

                        try:  #174 (line in Coconut source)
                            _coconut_tre_check_0 = lex is _coconut_recursive_func_1  #174 (line in Coconut source)
                        except _coconut.NameError:  #174 (line in Coconut source)
                            _coconut_tre_check_0 = False  #174 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #174 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(s.lstrip())  #174 (line in Coconut source)
                            continue  #174 (line in Coconut source)
                        else:  #174 (line in Coconut source)
                            return _coconut_tail_call_of(lex)(s.lstrip())  #174 (line in Coconut source)

                    else:  #174 (line in Coconut source)
                        _coconut_match_check_4 = False  #174 (line in Coconut source)

            if not _coconut_match_check_4:  #175 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #175 (line in Coconut source)
                if _coconut_match_args_len == 1:  #175 (line in Coconut source)
                    if _coconut_match_args[0] == "":  #175 (line in Coconut source)
                        if not _coconut_match_kwargs:  #175 (line in Coconut source)
                            _coconut_match_check_4 = True  #175 (line in Coconut source)
                if _coconut_match_check_4:  #175 (line in Coconut source)

                    return [("", ""),]  #175 (line in Coconut source)

            if not _coconut_match_check_4:  #176 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #176 (line in Coconut source)
                if _coconut_match_args_len == 1:  #176 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("'")):  #176 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_args[0][1:]  #176 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_17  #176 (line in Coconut source)
                        if not _coconut_match_kwargs:  #176 (line in Coconut source)
                            _coconut_match_check_4 = True  #176 (line in Coconut source)
                if _coconut_match_check_4:  #176 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #176 (line in Coconut source)

                    return [("'" + ch + "'", t[1:])  #177 (line in Coconut source)
                        for ch, t in lexLitChar(rest)  #178 (line in Coconut source)
                        if ch != "'" and t[:1] == "'"]  #179 (line in Coconut source)

            if not _coconut_match_check_4:  #181 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #181 (line in Coconut source)
                if _coconut_match_args_len == 1:  #181 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith('"')):  #181 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_args[0][1:]  #181 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_18  #181 (line in Coconut source)
                        if not _coconut_match_kwargs:  #181 (line in Coconut source)
                            _coconut_match_check_4 = True  #181 (line in Coconut source)
                if _coconut_match_check_4:  #181 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #181 (line in Coconut source)

                    return [('"' + rest[:len(rest) - len(t)], t) for _, t in _read_string_body((), rest)]  #182 (line in Coconut source)

            if not _coconut_match_check_4:  #184 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #184 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #184 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #184 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_19  #184 (line in Coconut source)
                    if not _coconut_match_kwargs:  #184 (line in Coconut source)
                        _coconut_match_check_4 = True  #184 (line in Coconut source)
                if _coconut_match_check_4:  #184 (line in Coconut source)
                    s = _coconut_match_set_name_s  #184 (line in Coconut source)
                    if s[0] in _single_chars:  #184 (line in Coconut source)

                        return [(s[0], s[1:]),]  #184 (line in Coconut source)
                    else:  #184 (line in Coconut source)
                        _coconut_match_check_4 = False  #184 (line in Coconut source)

            if not _coconut_match_check_4:  #185 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #185 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #185 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #185 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_20  #185 (line in Coconut source)
                    if not _coconut_match_kwargs:  #185 (line in Coconut source)
                        _coconut_match_check_4 = True  #185 (line in Coconut source)
                if _coconut_match_check_4:  #185 (line in Coconut source)
                    s = _coconut_match_set_name_s  #185 (line in Coconut source)
                    if s[0] in _symbol_chars:  #185 (line in Coconut source)

                        return [_span(lambda x: x in _symbol_chars, s),]  #185 (line in Coconut source)
                    else:  #185 (line in Coconut source)
                        _coconut_match_check_4 = False  #185 (line in Coconut source)

            if not _coconut_match_check_4:  #186 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #186 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #186 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #186 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_21  #186 (line in Coconut source)
                    if not _coconut_match_kwargs:  #186 (line in Coconut source)
                        _coconut_match_check_4 = True  #186 (line in Coconut source)
                if _coconut_match_check_4:  #186 (line in Coconut source)
                    s = _coconut_match_set_name_s  #186 (line in Coconut source)
                    if s[0].isalpha():  #186 (line in Coconut source)

                        return [_span(_is_id_char, s),]  #186 (line in Coconut source)
                    else:  #186 (line in Coconut source)
                        _coconut_match_check_4 = False  #186 (line in Coconut source)

            if not _coconut_match_check_4:  #187 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #187 (line in Coconut source)
                if _coconut_match_args_len == 1:  #187 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("0")):  #187 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_args[0][1:]  #187 (line in Coconut source)
                        _coconut_match_set_name_based = _coconut_match_temp_22  #187 (line in Coconut source)
                        if not _coconut_match_kwargs:  #187 (line in Coconut source)
                            _coconut_match_check_4 = True  #187 (line in Coconut source)
                if _coconut_match_check_4:  #187 (line in Coconut source)
                    based = _coconut_match_set_name_based  #187 (line in Coconut source)
                    if based[:1].lower() in _base_digits and based[1:2] and based[1] in _base_digits[based[0].lower()]:  #189 (line in Coconut source)

                        _coconut_where_ds_2, _coconut_where_rest_2 = _span(lambda x: x in _base_digits[based[0].lower()], based[1:])  #194 (line in Coconut source)
                        return [("0" + based[0] + _coconut_where_ds_2, _coconut_where_rest_2),]  #193 (line in Coconut source)

                    else:  #189 (line in Coconut source)
                        _coconut_match_check_4 = False  #187 (line in Coconut source)

            if not _coconut_match_check_4:  #195 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #195 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #195 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #195 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_23  #195 (line in Coconut source)
                    if not _coconut_match_kwargs:  #195 (line in Coconut source)
                        _coconut_match_check_4 = True  #195 (line in Coconut source)
                if _coconut_match_check_4:  #195 (line in Coconut source)
                    s = _coconut_match_set_name_s  #195 (line in Coconut source)
                    if s[0].isdigit():  #195 (line in Coconut source)

                        _coconut_where_ds_3, _coconut_where_t_0 = _span(((lambda _coconut_obj: _coconut_obj.isdigit()) if TYPE_CHECKING else _coconut.operator.methodcaller("isdigit")), s)  #197 (line in Coconut source)
                        return [(_coconut_where_ds_3 + fe, u) for fe, u in _lex_frac_exp(_coconut_where_t_0)]  #196 (line in Coconut source)

                    else:  #195 (line in Coconut source)
                        _coconut_match_check_4 = False  #195 (line in Coconut source)

            if not _coconut_match_check_4:  #198 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #198 (line in Coconut source)
                if _coconut_match_args_len == 1:  #198 (line in Coconut source)
                    if not _coconut_match_kwargs:  #198 (line in Coconut source)
                        _coconut_match_check_4 = True  #198 (line in Coconut source)
                if _coconut_match_check_4:  #198 (line in Coconut source)

                    return []  #198 (line in Coconut source)






            if _coconut_match_check_4 is False:  #167 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def lex', _coconut_match_args, _coconut_match_kwargs)  #167 (line in Coconut source)
            return None  #167 (line in Coconut source)

    _coconut_recursive_func_1 = lex  #167 (line in Coconut source)



def _expect(token: str, s: str) -> _coconut.typing.Optional[str]:  #204 (line in Coconut source)
    """The rest of s after token, if token comes next."""  #205 (line in Coconut source)
    _coconut_match_to_0 = lex(s)  #206 (line in Coconut source)
    _coconut_match_check_5 = False  #206 (line in Coconut source)
    if TYPE_CHECKING:  #206 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_match_to_0,)))  #206 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #206 (line in Coconut source)
        rest = _coconut_sentinel  #206 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_to_0) == 1):  #206 (line in Coconut source)
        _coconut_match_temp_24 = _coconut_match_to_0[0]  #206 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_24) == 2) and (_coconut_match_temp_24[0] == token):  #206 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_24[1]  #206 (line in Coconut source)
            _coconut_match_check_5 = True  #206 (line in Coconut source)
    if _coconut_match_check_5:  #206 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #206 (line in Coconut source)
    if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)):  #206 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'match [(==token, rest)] in lex(s):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #206 (line in Coconut source)
    if _coconut_match_check_5:  #206 (line in Coconut source)
        return rest  #207 (line in Coconut source)
    return None  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expect)  #204 (line in Coconut source)


def _after(tokens: _coconut.typing.Iterable[str], s: str) -> _coconut.typing.Sequence[str]:  #211 (line in Coconut source)
    """The rest of s after tokens, if they come next (as a list of zero or one strs)."""  #212 (line in Coconut source)
    return reduce(  #213 (line in Coconut source)
        lambda rests, token: [  #214 (line in Coconut source)
            u for t in rests for u in (_expect(token, t),) if u is not None],  #215 (line in Coconut source)
        tokens,  #217 (line in Coconut source)
        [s,])  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after)  #211 (line in Coconut source)


if TYPE_CHECKING:  #222 (line in Coconut source)
    def _read_number_token(token: str) -> T.Any:  #222 (line in Coconut source)

        if token[:2].lower() in ("0x", "0o", "0b"):  #224 (line in Coconut source)
            return int(token, 0)  #224 (line in Coconut source)
        if any((c in token for c in ".eE")):  #225 (line in Coconut source)
            return float(token)  #225 (line in Coconut source)
        return int(token)  #226 (line in Coconut source)


# A "fromList [...]" is read before its type is known, which can be one that
# keeps the order of the list, or its duplicates.


else:  #222 (line in Coconut source)
    @_coconut_match_params('0 token', {"token": 'str', "return": 'T.Any'})  #222 (line in Coconut source)
    def _read_number_token(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #222 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #222 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #222 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #222 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #222 (line in Coconut source)
        if not _coconut_match_check_6:  #224 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #224 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("token" in _coconut_match_kwargs)):  #224 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("token")  #224 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_25  #224 (line in Coconut source)
                if not _coconut_match_kwargs:  #224 (line in Coconut source)
                    _coconut_match_check_6 = True  #224 (line in Coconut source)
            if _coconut_match_check_6:  #224 (line in Coconut source)
                token = _coconut_match_set_name_token  #224 (line in Coconut source)
                if token[:2].lower() in ("0x", "0o", "0b"):  #224 (line in Coconut source)

                    return int(token, 0)  #224 (line in Coconut source)
                else:  #224 (line in Coconut source)
                    _coconut_match_check_6 = False  #224 (line in Coconut source)

        if not _coconut_match_check_6:  #225 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #225 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("token" in _coconut_match_kwargs)):  #225 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("token")  #225 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_26  #225 (line in Coconut source)
                if not _coconut_match_kwargs:  #225 (line in Coconut source)
                    _coconut_match_check_6 = True  #225 (line in Coconut source)
            if _coconut_match_check_6:  #225 (line in Coconut source)
                token = _coconut_match_set_name_token  #225 (line in Coconut source)
                if any((c in token for c in ".eE")):  #225 (line in Coconut source)

                    return float(token)  #225 (line in Coconut source)
                else:  #225 (line in Coconut source)
                    _coconut_match_check_6 = False  #225 (line in Coconut source)

        if not _coconut_match_check_6:  #226 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #226 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("token" in _coconut_match_kwargs)):  #226 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("token")  #226 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_27  #226 (line in Coconut source)
                if not _coconut_match_kwargs:  #226 (line in Coconut source)
                    _coconut_match_check_6 = True  #226 (line in Coconut source)
            if _coconut_match_check_6:  #226 (line in Coconut source)
                token = _coconut_match_set_name_token  #226 (line in Coconut source)

                return int(token)  #226 (line in Coconut source)







        if _coconut_match_check_6 is False:  #222 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_number_token', _coconut_match_args, _coconut_match_kwargs)  #222 (line in Coconut source)




class _ListedDict(dict):  #233 (line in Coconut source)
    listed: T.List[T.Any]  #234 (line in Coconut source)


    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #234 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #234 (line in Coconut source)

class _ListedSet(set):  #237 (line in Coconut source)
    listed: T.List[T.Any]  #238 (line in Coconut source)


    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #238 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #238 (line in Coconut source)

def _from_list(items: T.List[T.Any]) -> T.Any:  #241 (line in Coconut source)
    """The dict or set of what's in a list, which keeps the list."""  #242 (line in Coconut source)
    pairs = all(((isinstance)(x, tuple) and len(x) == 2 for x in items))  #243 (line in Coconut source)
    found = (  #244 (line in Coconut source)
        _ListedDict(items)  #245 (line in Coconut source)
        if pairs  #246 (line in Coconut source)
        else _ListedSet((tuple(x) if (isinstance)(x, list) else x for x in items)))  #247 (line in Coconut source)
    found.listed = items  # NOQA (setting the field of a new object)  #249 (line in Coconut source)
    return found  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_list)  #241 (line in Coconut source)


if TYPE_CHECKING:  #253 (line in Coconut source)
    @_coconut_tco  #253 (line in Coconut source)
    def _plain(x: T.Any) -> T.Any:  #253 (line in Coconut source)
        """What was read, with ordinary dicts and sets."""  #253 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(_ListedDict, _coconut.typing.cast(_ListedDict, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #256 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #256 (line in Coconut source)
            _coconut_case_x_0 = x  #256 (line in Coconut source)
            return {_plain(k): _plain(v) for k, v in _coconut_case_x_0.items()}  #256 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(_ListedSet, _coconut.typing.cast(_ListedSet, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #257 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #257 (line in Coconut source)
            _coconut_case_x_1 = x  #257 (line in Coconut source)
            return set(map(_plain, _coconut_case_x_1))  #257 (line in Coconut source)
        if _coconut.isinstance(x, list):  #258 (line in Coconut source)
            _coconut_case_x_2 = x  #258 (line in Coconut source)
            return [_plain(y) for y in _coconut_case_x_2]  #258 (line in Coconut source)
        _coconut_case_x_3 = x  #259 (line in Coconut source)
        if type(_coconut_case_x_3) is tuple:  #259 (line in Coconut source)
            return tuple(map(_plain, _coconut_case_x_3))  #259 (line in Coconut source)
        _coconut_case_item_13 = x  #260 (line in Coconut source)
        if _coconut.bool():  #262 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #260 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, tuple)  #262 (line in Coconut source)
            if (hasattr)(_coconut_case_x_4, "_fields"):  #262 (line in Coconut source)
                return type(_coconut_case_x_4)(*map(_plain, tuple.__iter__(_coconut_case_x_4)))  #263 (line in Coconut source)
        _coconut_case_x_5 = _coconut_sentinel  #264 (line in Coconut source)
        return _coconut_case_x_5  #264 (line in Coconut source)


else:  #253 (line in Coconut source)
    @_coconut_tco  #253 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.Any'})  #253 (line in Coconut source)
    def _plain(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #253 (line in Coconut source)
        """What was read, with ordinary dicts and sets."""  #253 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #253 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #253 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #253 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #253 (line in Coconut source)
        if not _coconut_match_check_7:  #256 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #256 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #256 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #256 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_28, _ListedDict):  #256 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_28  #256 (line in Coconut source)
                    if not _coconut_match_kwargs:  #256 (line in Coconut source)
                        _coconut_match_check_7 = True  #256 (line in Coconut source)
            if _coconut_match_check_7:  #256 (line in Coconut source)
                x = _coconut_match_set_name_x  #256 (line in Coconut source)

                return {_plain(k): _plain(v) for k, v in x.items()}  #256 (line in Coconut source)

        if not _coconut_match_check_7:  #257 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #257 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #257 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #257 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_29, _ListedSet):  #257 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_29  #257 (line in Coconut source)
                    if not _coconut_match_kwargs:  #257 (line in Coconut source)
                        _coconut_match_check_7 = True  #257 (line in Coconut source)
            if _coconut_match_check_7:  #257 (line in Coconut source)
                x = _coconut_match_set_name_x  #257 (line in Coconut source)

                return set(map(_plain, x))  #257 (line in Coconut source)

        if not _coconut_match_check_7:  #258 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #258 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #258 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #258 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_30, list):  #258 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_30  #258 (line in Coconut source)
                    if not _coconut_match_kwargs:  #258 (line in Coconut source)
                        _coconut_match_check_7 = True  #258 (line in Coconut source)
            if _coconut_match_check_7:  #258 (line in Coconut source)
                x = _coconut_match_set_name_x  #258 (line in Coconut source)

                return [_plain(y) for y in x]  #258 (line in Coconut source)

        if not _coconut_match_check_7:  #259 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #259 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #259 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #259 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_31  #259 (line in Coconut source)
                if not _coconut_match_kwargs:  #259 (line in Coconut source)
                    _coconut_match_check_7 = True  #259 (line in Coconut source)
            if _coconut_match_check_7:  #259 (line in Coconut source)
                x = _coconut_match_set_name_x  #259 (line in Coconut source)
                if type(x) is tuple:  #259 (line in Coconut source)

                    return tuple(map(_plain, x))  #259 (line in Coconut source)
                else:  #259 (line in Coconut source)
                    _coconut_match_check_7 = False  #259 (line in Coconut source)

        if not _coconut_match_check_7:  #260 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #260 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #260 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #260 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_32, tuple):  #260 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_32  #260 (line in Coconut source)
                    if not _coconut_match_kwargs:  #260 (line in Coconut source)
                        _coconut_match_check_7 = True  #260 (line in Coconut source)
            if _coconut_match_check_7:  #260 (line in Coconut source)
                x = _coconut_match_set_name_x  #260 (line in Coconut source)
                if (hasattr)(x, "_fields"):  #262 (line in Coconut source)

                    return _coconut_tail_call_of(type(x))(*map(_plain, tuple.__iter__(x)))  #263 (line in Coconut source)
                else:  #262 (line in Coconut source)
                    _coconut_match_check_7 = False  #260 (line in Coconut source)

        if not _coconut_match_check_7:  #264 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #264 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #264 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #264 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_33  #264 (line in Coconut source)
                if not _coconut_match_kwargs:  #264 (line in Coconut source)
                    _coconut_match_check_7 = True  #264 (line in Coconut source)
            if _coconut_match_check_7:  #264 (line in Coconut source)
                x = _coconut_match_set_name_x  #264 (line in Coconut source)

                return x  #264 (line in Coconut source)



        if _coconut_match_check_7 is False:  #253 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _plain', _coconut_match_args, _coconut_match_kwargs)  #253 (line in Coconut source)




if TYPE_CHECKING:  #267 (line in Coconut source)
    @_coconut_tco  #267 (line in Coconut source)
    def _read_items(close: str, states: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], str])], done: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]:  #267 (line in Coconut source)
        """
    Read the rest of comma-separated sequences up to close: states holds the
    partial parses (items so far, rest of the input), and done the complete
    ones. Tail-recursive, so long lists don't overflow the stack.
    """  #267 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((states,)))  #278 (line in Coconut source)
        if _coconut.isinstance(states, _coconut.abc.Sequence) and not _coconut.isinstance(states, (_coconut.str, _coconut.bytes)) and _coconut.len(states) == 0:  #278 (line in Coconut source)
            return done  #278 (line in Coconut source)
        return _read_items(  #279 (line in Coconut source)
            close, [  #280 (line in Coconut source)
                (acc + (x,), u)  #282 (line in Coconut source)
                for acc, t in states  #283 (line in Coconut source)
                for v in _after([",",], t)  #284 (line in Coconut source)
                for x, u in _reads_prec(0, v)],  #285 (line in Coconut source)
            list(done) + [  #287 (line in Coconut source)
                (list(acc), end) for acc, t in states for end in _after([close,], t)])  #288 (line in Coconut source)


else:  #267 (line in Coconut source)
    @_coconut_tco  #267 (line in Coconut source)
    @_coconut_match_params('0 close, states, done', {"close": 'str', "states": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], str])]', "done": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]'})  #267 (line in Coconut source)
    def _read_items(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #267 (line in Coconut source)
        """
    Read the rest of comma-separated sequences up to close: states holds the
    partial parses (items so far, rest of the input), and done the complete
    ones. Tail-recursive, so long lists don't overflow the stack.
    """  #267 (line in Coconut source)
        def _coconut_mock_2(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #267 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #267 (line in Coconut source)
        while True:  #267 (line in Coconut source)

            _coconut_match_check_8 = False  # type: _coconut.bool  #267 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #267 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #267 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #267 (line in Coconut source)
            if not _coconut_match_check_8:  #278 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #278 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #278 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[1]  #278 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #278 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list) or _coconut.isinstance(_coconut_match_temp_34, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_34) == 0):  #278 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_35  #278 (line in Coconut source)
                        if not _coconut_match_kwargs:  #278 (line in Coconut source)
                            _coconut_match_check_8 = True  #278 (line in Coconut source)
                if _coconut_match_check_8:  #278 (line in Coconut source)
                    done = _coconut_match_set_name_done  #278 (line in Coconut source)
                    if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_34, _coconut.str_like_types)):  #278 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [], done)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #278 (line in Coconut source)

                    return done  #278 (line in Coconut source)

            if not _coconut_match_check_8:  #279 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #279 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("close" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("states" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #279 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("close")  #279 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("states")  #279 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #279 (line in Coconut source)
                    _coconut_match_set_name_close = _coconut_match_temp_36  #279 (line in Coconut source)
                    _coconut_match_set_name_states = _coconut_match_temp_37  #279 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_temp_38  #279 (line in Coconut source)
                    if not _coconut_match_kwargs:  #279 (line in Coconut source)
                        _coconut_match_check_8 = True  #279 (line in Coconut source)
                if _coconut_match_check_8:  #279 (line in Coconut source)
                    close = _coconut_match_set_name_close  #279 (line in Coconut source)
                    states = _coconut_match_set_name_states  #279 (line in Coconut source)
                    done = _coconut_match_set_name_done  #279 (line in Coconut source)

                    try:  #279 (line in Coconut source)
                        _coconut_tre_check_0 = _read_items is _coconut_recursive_func_2  #279 (line in Coconut source)
                    except _coconut.NameError:  #279 (line in Coconut source)
                        _coconut_tre_check_0 = False  #279 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #279 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_2(close, [  #279 (line in Coconut source)
                                (acc + (x,), u)  #282 (line in Coconut source)
                                for acc, t in states  #283 (line in Coconut source)
                                for v in _after([",",], t)  #284 (line in Coconut source)
                                for x, u in _reads_prec(0, v)],  #285 (line in Coconut source)
                            list(done) + [  #287 (line in Coconut source)
                                (list(acc), end) for acc, t in states for end in _after([close,], t)])  #288 (line in Coconut source)
                        continue  #279 (line in Coconut source)
                    else:  #279 (line in Coconut source)
                        return _coconut_tail_call_of(_read_items)(  #279 (line in Coconut source)
                            close, [  #280 (line in Coconut source)
                                (acc + (x,), u)  #282 (line in Coconut source)
                                for acc, t in states  #283 (line in Coconut source)
                                for v in _after([",",], t)  #284 (line in Coconut source)
                                for x, u in _reads_prec(0, v)],  #285 (line in Coconut source)
                            list(done) + [  #287 (line in Coconut source)
                                (list(acc), end) for acc, t in states for end in _after([close,], t)])  #288 (line in Coconut source)




            if _coconut_match_check_8 is False:  #267 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _read_items', _coconut_match_args, _coconut_match_kwargs)  #267 (line in Coconut source)
            return None  #267 (line in Coconut source)

    _coconut_recursive_func_2 = _read_items  #267 (line in Coconut source)



@_coconut_tco  #293 (line in Coconut source)
def _read_sequence(close: str, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]:  #293 (line in Coconut source)
    """Read a comma-separated sequence up to close (after the opening bracket)."""  #294 (line in Coconut source)
    if TYPE_CHECKING:  #295 (line in Coconut source)
        return [([], end) for end in _after([close,], s)] or _read_items(  #295 (line in Coconut source)
            close, [((x,), t) for x, t in _reads_prec(0, s)], [])  #296 (line in Coconut source)
    else:  #295 (line in Coconut source)
        _coconut_tail_operand_0 = [([], end) for end in _after([close,], s)]  #295 (line in Coconut source)
        if _coconut_tail_operand_0:  #295 (line in Coconut source)
            return _coconut_tail_operand_0  #295 (line in Coconut source)
        return _coconut_tail_call_of(_read_items)(  #295 (line in Coconut source)
            close, [((x,), t) for x, t in _reads_prec(0, s)], [])  #296 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_sequence)  #293 (line in Coconut source)


if TYPE_CHECKING:  #300 (line in Coconut source)
    def _read_constructor_args(con: T.Any, acc: T.Tuple[T.Any, ...], s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #300 (line in Coconut source)
        """Read the rest of a constructor's arguments (after the ones in acc)."""  #300 (line in Coconut source)

        _coconut_case_con_0 = con  #303 (line in Coconut source)
        if len(acc) == len(_coconut_case_con_0._fields):  #303 (line in Coconut source)
            return [(_coconut_case_con_0(*acc), s),]  #303 (line in Coconut source)
        return [  #304 (line in Coconut source)
            r  #305 (line in Coconut source)
            for x, t in _reads_prec(11, s)  #306 (line in Coconut source)
            for r in _read_constructor_args(con, acc + (x,), t)]  #307 (line in Coconut source)


else:  #300 (line in Coconut source)
    @_coconut_match_params('0 con, acc, s', {"con": 'T.Any', "acc": 'T.Tuple[T.Any, ...]', "s": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #300 (line in Coconut source)
    def _read_constructor_args(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #300 (line in Coconut source)
        """Read the rest of a constructor's arguments (after the ones in acc)."""  #300 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #300 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #300 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #300 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #300 (line in Coconut source)
        if not _coconut_match_check_9:  #303 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #303 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #303 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("con")  #303 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("acc")  #303 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #303 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_39  #303 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_40  #303 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_41  #303 (line in Coconut source)
                if not _coconut_match_kwargs:  #303 (line in Coconut source)
                    _coconut_match_check_9 = True  #303 (line in Coconut source)
            if _coconut_match_check_9:  #303 (line in Coconut source)
                con = _coconut_match_set_name_con  #303 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #303 (line in Coconut source)
                s = _coconut_match_set_name_s  #303 (line in Coconut source)
                if len(acc) == len(con._fields):  #303 (line in Coconut source)

                    return [(con(*acc), s),]  #303 (line in Coconut source)
                else:  #303 (line in Coconut source)
                    _coconut_match_check_9 = False  #303 (line in Coconut source)

        if not _coconut_match_check_9:  #304 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #304 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #304 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("con")  #304 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("acc")  #304 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #304 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_42  #304 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_43  #304 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_44  #304 (line in Coconut source)
                if not _coconut_match_kwargs:  #304 (line in Coconut source)
                    _coconut_match_check_9 = True  #304 (line in Coconut source)
            if _coconut_match_check_9:  #304 (line in Coconut source)
                con = _coconut_match_set_name_con  #304 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #304 (line in Coconut source)
                s = _coconut_match_set_name_s  #304 (line in Coconut source)

                return [r  #305 (line in Coconut source)
                    for x, t in _reads_prec(11, s)  #306 (line in Coconut source)
                    for r in _read_constructor_args(con, acc + (x,), t)]  #307 (line in Coconut source)



        if _coconut_match_check_9 is False:  #300 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_constructor_args', _coconut_match_args, _coconut_match_kwargs)  #300 (line in Coconut source)




if TYPE_CHECKING:  #311 (line in Coconut source)
    def _read_record(con: T.Any, acc: T.Tuple[T.Any, ...], s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #311 (line in Coconut source)
        """Read the rest of the {field = value, ...} part of record syntax (after the fields in acc)."""  #311 (line in Coconut source)

        _coconut_case_con_1 = con  #314 (line in Coconut source)
        if len(acc) == len(_coconut_case_con_1._fields):  #318 (line in Coconut source)
            return [(_coconut_case_con_1(*acc), t) for t in _after(["}",], s)]  #319 (line in Coconut source)
        _coconut_case_con_2 = _coconut_sentinel  #320 (line in Coconut source)
        return [  #320 (line in Coconut source)
            r  #321 (line in Coconut source)
            for t in _after(["," if acc else "{", _coconut_case_con_2._fields[len(acc)], "="], s)  #322 (line in Coconut source)
            for x, u in _reads_prec(0, t)  #323 (line in Coconut source)
            for r in _read_record(_coconut_case_con_2, acc + (x,), u)]  #324 (line in Coconut source)


else:  #311 (line in Coconut source)
    @_coconut_match_params('0 con, acc, s', {"con": 'T.Any', "acc": 'T.Tuple[T.Any, ...]', "s": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #311 (line in Coconut source)
    def _read_record(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #311 (line in Coconut source)
        """Read the rest of the {field = value, ...} part of record syntax (after the fields in acc)."""  #311 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #311 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #311 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #311 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #311 (line in Coconut source)
        if not _coconut_match_check_10:  #314 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #314 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #314 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("con")  #314 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("acc")  #314 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #314 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_45  #314 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_46  #314 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_47  #314 (line in Coconut source)
                if not _coconut_match_kwargs:  #314 (line in Coconut source)
                    _coconut_match_check_10 = True  #314 (line in Coconut source)
            if _coconut_match_check_10:  #314 (line in Coconut source)
                con = _coconut_match_set_name_con  #314 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #314 (line in Coconut source)
                s = _coconut_match_set_name_s  #314 (line in Coconut source)
                if len(acc) == len(con._fields):  #318 (line in Coconut source)

                    return [(con(*acc), t) for t in _after(["}",], s)]  #319 (line in Coconut source)
                else:  #318 (line in Coconut source)
                    _coconut_match_check_10 = False  #314 (line in Coconut source)

        if not _coconut_match_check_10:  #320 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #320 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #320 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("con")  #320 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("acc")  #320 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #320 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_48  #320 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_49  #320 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_50  #320 (line in Coconut source)
                if not _coconut_match_kwargs:  #320 (line in Coconut source)
                    _coconut_match_check_10 = True  #320 (line in Coconut source)
            if _coconut_match_check_10:  #320 (line in Coconut source)
                con = _coconut_match_set_name_con  #320 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #320 (line in Coconut source)
                s = _coconut_match_set_name_s  #320 (line in Coconut source)

                return [r  #321 (line in Coconut source)
                    for t in _after(["," if acc else "{", con._fields[len(acc)], "="], s)  #322 (line in Coconut source)
                    for x, u in _reads_prec(0, t)  #323 (line in Coconut source)
                    for r in _read_record(con, acc + (x,), u)]  #324 (line in Coconut source)



        if _coconut_match_check_10 is False:  #311 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_record', _coconut_match_args, _coconut_match_kwargs)  #311 (line in Coconut source)




if TYPE_CHECKING:  #328 (line in Coconut source)
    @_coconut_tco  #328 (line in Coconut source)
    def _read_constructor(d: int, con: T.Any, rest: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #328 (line in Coconut source)

        _coconut_case_con_3 = con  #330 (line in Coconut source)
        if not _coconut_case_con_3._fields:  #330 (line in Coconut source)
            return [(_coconut_case_con_3(), rest),]  #330 (line in Coconut source)
        _coconut_case_con_4 = con  #331 (line in Coconut source)
        if getattr(_coconut_case_con_4, "__record_syntax__", False) and d <= 11:  #335 (line in Coconut source)
            return _read_record(_coconut_case_con_4, (), rest)  #336 (line in Coconut source)
        _coconut_case_con_5 = _coconut_sentinel  #337 (line in Coconut source)
        if d <= 10:  #337 (line in Coconut source)
            return _read_constructor_args(_coconut_case_con_5, (), rest)  #337 (line in Coconut source)
        return []  #338 (line in Coconut source)


else:  #328 (line in Coconut source)
    @_coconut_tco  #328 (line in Coconut source)
    @_coconut_match_params('0 d, con, rest', {"d": 'int', "con": 'T.Any', "rest": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #328 (line in Coconut source)
    def _read_constructor(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #328 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #328 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #328 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #328 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #328 (line in Coconut source)
        if not _coconut_match_check_11:  #330 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #330 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #330 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("con")  #330 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #330 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_51  #330 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_52  #330 (line in Coconut source)
                if not _coconut_match_kwargs:  #330 (line in Coconut source)
                    _coconut_match_check_11 = True  #330 (line in Coconut source)
            if _coconut_match_check_11:  #330 (line in Coconut source)
                con = _coconut_match_set_name_con  #330 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #330 (line in Coconut source)
                if not con._fields:  #330 (line in Coconut source)

                    return [(con(), rest),]  #330 (line in Coconut source)
                else:  #330 (line in Coconut source)
                    _coconut_match_check_11 = False  #330 (line in Coconut source)

        if not _coconut_match_check_11:  #331 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #331 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #331 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #331 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("con")  #331 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #331 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_53  #331 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_54  #331 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_55  #331 (line in Coconut source)
                if not _coconut_match_kwargs:  #331 (line in Coconut source)
                    _coconut_match_check_11 = True  #331 (line in Coconut source)
            if _coconut_match_check_11:  #331 (line in Coconut source)
                d = _coconut_match_set_name_d  #331 (line in Coconut source)
                con = _coconut_match_set_name_con  #331 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #331 (line in Coconut source)
                if getattr(con, "__record_syntax__", False) and d <= 11:  #335 (line in Coconut source)

                    return _coconut_tail_call_of(_read_record)(con, (), rest)  #336 (line in Coconut source)
                else:  #335 (line in Coconut source)
                    _coconut_match_check_11 = False  #331 (line in Coconut source)

        if not _coconut_match_check_11:  #337 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #337 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #337 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #337 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("con")  #337 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #337 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_56  #337 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_57  #337 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_58  #337 (line in Coconut source)
                if not _coconut_match_kwargs:  #337 (line in Coconut source)
                    _coconut_match_check_11 = True  #337 (line in Coconut source)
            if _coconut_match_check_11:  #337 (line in Coconut source)
                d = _coconut_match_set_name_d  #337 (line in Coconut source)
                con = _coconut_match_set_name_con  #337 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #337 (line in Coconut source)
                if d <= 10:  #337 (line in Coconut source)

                    return _coconut_tail_call_of(_read_constructor_args)(con, (), rest)  #337 (line in Coconut source)
                else:  #337 (line in Coconut source)
                    _coconut_match_check_11 = False  #337 (line in Coconut source)

        if not _coconut_match_check_11:  #338 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #338 (line in Coconut source)
            if _coconut_match_args_len == 3:  #338 (line in Coconut source)
                if not _coconut_match_kwargs:  #338 (line in Coconut source)
                    _coconut_match_check_11 = True  #338 (line in Coconut source)
            if _coconut_match_check_11:  #338 (line in Coconut source)

                return []  #338 (line in Coconut source)



        if _coconut_match_check_11 is False:  #328 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_constructor', _coconut_match_args, _coconut_match_kwargs)  #328 (line in Coconut source)




if TYPE_CHECKING:  #341 (line in Coconut source)
    @_coconut_tco  #341 (line in Coconut source)
    def _read_token(d: int, token: str, rest: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #341 (line in Coconut source)
        """Read the value that starts with token (with rest after it) at precedence d."""  #341 (line in Coconut source)

        if token == "":  #344 (line in Coconut source)
            return []  #344 (line in Coconut source)
        if token == "(":  #345 (line in Coconut source)
            return [(items[0] if len(items) == 1 else tuple(items), t)  #346 (line in Coconut source)
                for items, t in _read_sequence(")", rest)]  #347 (line in Coconut source)
        if token == "[":  #349 (line in Coconut source)
            return _read_sequence("]", rest)  #349 (line in Coconut source)
        if token[0].isdigit():  #350 (line in Coconut source)
            return [(_read_number_token(token), rest),]  #350 (line in Coconut source)
        if token == "-":  #351 (line in Coconut source)
            if d <= 6:  #351 (line in Coconut source)
                return [(-x, t) for x, t in _read_atom(7, rest) if (isinstance)(x, (int, float, _Fraction))]  #352 (line in Coconut source)
        _coconut_case_item_14 = token  #354 (line in Coconut source)
        if _coconut.bool():  #354 (line in Coconut source)
            _coconut_case_body_0 = _coconut_sentinel  #354 (line in Coconut source)
            return [(val, rest) for val, _ in _read_string_body((), _coconut_case_body_0)]  #354 (line in Coconut source)
        _coconut_case_item_15 = token  #355 (line in Coconut source)
        if _coconut.bool():  #355 (line in Coconut source)
            _coconut_case_body_1 = _coconut_sentinel  #355 (line in Coconut source)
            return [(c, rest) for c, _ in readLitChar(_coconut_case_body_1[:-1])]  #355 (line in Coconut source)
        if (token == "True" or token == "False"):  #356 (line in Coconut source)
            _coconut_case_token_0 = token  #356 (line in Coconut source)
            return [(_coconut_case_token_0 == "True", rest),]  #356 (line in Coconut source)
        if token == "fromList":  #357 (line in Coconut source)
            if d <= 10:  #357 (line in Coconut source)
                return [(_from_list(items), t)  #358 (line in Coconut source)
                    for items, t in _reads_prec(11, rest)  #359 (line in Coconut source)
                    if (isinstance)(items, list)]  #360 (line in Coconut source)
        # (how a tuple of one element is shown)
        if token == "MkSolo":  #363 (line in Coconut source)
            if d <= 10:  #363 (line in Coconut source)
                return [((x,), t) for x, t in _reads_prec(11, rest)]  #363 (line in Coconut source)
        if (token == "NaN" or  #364 (line in Coconut source)
            token == "Infinity"):  #365 (line in Coconut source)
            _coconut_case_token_1 = token  #365 (line in Coconut source)
            return [(float(_coconut_case_token_1.lower().replace("infinity", "inf")), rest),]  #365 (line in Coconut source)
        return next(filter(bool, (  #367 (line in Coconut source)
            [r for con in cons for r in _read_constructor(d, con, rest)]  #368 (line in Coconut source)
            for cons in _constructors_named(token))), [])  #369 (line in Coconut source)


else:  #341 (line in Coconut source)
    @_coconut_tco  #341 (line in Coconut source)
    @_coconut_match_params('0 d, token, rest', {"d": 'int', "token": 'str', "rest": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #341 (line in Coconut source)
    def _read_token(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #341 (line in Coconut source)
        """Read the value that starts with token (with rest after it) at precedence d."""  #341 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #341 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #341 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #341 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #341 (line in Coconut source)
        if not _coconut_match_check_12:  #344 (line in Coconut source)
            if _coconut_match_args_len == 3:  #344 (line in Coconut source)
                if _coconut_match_args[1] == "":  #344 (line in Coconut source)
                    if not _coconut_match_kwargs:  #344 (line in Coconut source)
                        _coconut_match_check_12 = True  #344 (line in Coconut source)
            if _coconut_match_check_12:  #344 (line in Coconut source)

                return []  #344 (line in Coconut source)

        if not _coconut_match_check_12:  #345 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #345 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #345 (line in Coconut source)
                if _coconut_match_args[1] == "(":  #345 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #345 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_59  #345 (line in Coconut source)
                    if not _coconut_match_kwargs:  #345 (line in Coconut source)
                        _coconut_match_check_12 = True  #345 (line in Coconut source)
            if _coconut_match_check_12:  #345 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #345 (line in Coconut source)

                return [(items[0] if len(items) == 1 else tuple(items), t)  #346 (line in Coconut source)
                    for items, t in _read_sequence(")", rest)]  #347 (line in Coconut source)

        if not _coconut_match_check_12:  #349 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #349 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #349 (line in Coconut source)
                if _coconut_match_args[1] == "[":  #349 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #349 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_60  #349 (line in Coconut source)
                    if not _coconut_match_kwargs:  #349 (line in Coconut source)
                        _coconut_match_check_12 = True  #349 (line in Coconut source)
            if _coconut_match_check_12:  #349 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #349 (line in Coconut source)

                return _coconut_tail_call_of(_read_sequence)("]", rest)  #349 (line in Coconut source)

        if not _coconut_match_check_12:  #350 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #350 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("token" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #350 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("token")  #350 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #350 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_61  #350 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_62  #350 (line in Coconut source)
                if not _coconut_match_kwargs:  #350 (line in Coconut source)
                    _coconut_match_check_12 = True  #350 (line in Coconut source)
            if _coconut_match_check_12:  #350 (line in Coconut source)
                token = _coconut_match_set_name_token  #350 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #350 (line in Coconut source)
                if token[0].isdigit():  #350 (line in Coconut source)

                    return [(_read_number_token(token), rest),]  #350 (line in Coconut source)
                else:  #350 (line in Coconut source)
                    _coconut_match_check_12 = False  #350 (line in Coconut source)

        if not _coconut_match_check_12:  #351 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #351 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("d" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #351 (line in Coconut source)
                if _coconut_match_args[1] == "-":  #351 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #351 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #351 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_63  #351 (line in Coconut source)
                    if not _coconut_match_kwargs:  #351 (line in Coconut source)
                        _coconut_match_check_12 = True  #351 (line in Coconut source)
            if _coconut_match_check_12:  #351 (line in Coconut source)
                d = _coconut_match_set_name_d  #351 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #351 (line in Coconut source)
                if d <= 6:  #351 (line in Coconut source)

                    return [(-x, t) for x, t in _read_atom(7, rest) if (isinstance)(x, (int, float, _Fraction))]  #352 (line in Coconut source)
                else:  #351 (line in Coconut source)
                    _coconut_match_check_12 = False  #351 (line in Coconut source)

        if not _coconut_match_check_12:  #354 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #354 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #354 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith('"')):  #354 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #354 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_args[1][1:]  #354 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_64  #354 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_65  #354 (line in Coconut source)
                    if not _coconut_match_kwargs:  #354 (line in Coconut source)
                        _coconut_match_check_12 = True  #354 (line in Coconut source)
            if _coconut_match_check_12:  #354 (line in Coconut source)
                body = _coconut_match_set_name_body  #354 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #354 (line in Coconut source)

                return [(val, rest) for val, _ in _read_string_body((), body)]  #354 (line in Coconut source)

        if not _coconut_match_check_12:  #355 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #355 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #355 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith("'")):  #355 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #355 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_args[1][1:]  #355 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_66  #355 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_67  #355 (line in Coconut source)
                    if not _coconut_match_kwargs:  #355 (line in Coconut source)
                        _coconut_match_check_12 = True  #355 (line in Coconut source)
            if _coconut_match_check_12:  #355 (line in Coconut source)
                body = _coconut_match_set_name_body  #355 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #355 (line in Coconut source)

                return [(c, rest) for c, _ in readLitChar(body[:-1])]  #355 (line in Coconut source)

        if not _coconut_match_check_12:  #356 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #356 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("token" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #356 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("token")  #356 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #356 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_68  #356 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_69  #356 (line in Coconut source)
                if not _coconut_match_kwargs:  #356 (line in Coconut source)
                    _coconut_match_check_12 = True  #356 (line in Coconut source)
            if _coconut_match_check_12:  #356 (line in Coconut source)
                _coconut_match_check_12 = False  #356 (line in Coconut source)
                if not _coconut_match_check_12:  #356 (line in Coconut source)
                    if _coconut_match_temp_68 == "True":  #356 (line in Coconut source)
                        _coconut_match_check_12 = True  #356 (line in Coconut source)

                if not _coconut_match_check_12:  #356 (line in Coconut source)
                    if _coconut_match_temp_68 == "False":  #356 (line in Coconut source)
                        _coconut_match_check_12 = True  #356 (line in Coconut source)

            if _coconut_match_check_12:  #356 (line in Coconut source)
                token = _coconut_match_set_name_token  #356 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #356 (line in Coconut source)

                return [(token == "True", rest),]  #356 (line in Coconut source)

        if not _coconut_match_check_12:  #357 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #357 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("d" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #357 (line in Coconut source)
                if _coconut_match_args[1] == "fromList":  #357 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #357 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #357 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_70  #357 (line in Coconut source)
                    if not _coconut_match_kwargs:  #357 (line in Coconut source)
                        _coconut_match_check_12 = True  #357 (line in Coconut source)
            if _coconut_match_check_12:  #357 (line in Coconut source)
                d = _coconut_match_set_name_d  #357 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #357 (line in Coconut source)
                if d <= 10:  #357 (line in Coconut source)

                    return [(_from_list(items), t)  #358 (line in Coconut source)
                        for items, t in _reads_prec(11, rest)  #359 (line in Coconut source)
                        if (isinstance)(items, list)]  #360 (line in Coconut source)

                else:  #357 (line in Coconut source)
                    _coconut_match_check_12 = False  #357 (line in Coconut source)

        if not _coconut_match_check_12:  #363 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #363 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("d" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #363 (line in Coconut source)
                if _coconut_match_args[1] == "MkSolo":  #363 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #363 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #363 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_71  #363 (line in Coconut source)
                    if not _coconut_match_kwargs:  #363 (line in Coconut source)
                        _coconut_match_check_12 = True  #363 (line in Coconut source)
            if _coconut_match_check_12:  #363 (line in Coconut source)
                d = _coconut_match_set_name_d  #363 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #363 (line in Coconut source)
                if d <= 10:  #363 (line in Coconut source)

                    return [((x,), t) for x, t in _reads_prec(11, rest)]  #363 (line in Coconut source)
                else:  #363 (line in Coconut source)
                    _coconut_match_check_12 = False  #363 (line in Coconut source)

        if not _coconut_match_check_12:  #364 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #364 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("token" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #364 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("token")  #364 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #364 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_72  #364 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_73  #364 (line in Coconut source)
                if not _coconut_match_kwargs:  #364 (line in Coconut source)
                    _coconut_match_check_12 = True  #364 (line in Coconut source)
            if _coconut_match_check_12:  #364 (line in Coconut source)
                _coconut_match_check_12 = False  #364 (line in Coconut source)
                if not _coconut_match_check_12:  #364 (line in Coconut source)
                    if _coconut_match_temp_72 == "NaN":  #364 (line in Coconut source)
                        _coconut_match_check_12 = True  #364 (line in Coconut source)

                if not _coconut_match_check_12:  #364 (line in Coconut source)
                    if _coconut_match_temp_72 == "Infinity":  #364 (line in Coconut source)
                        _coconut_match_check_12 = True  #364 (line in Coconut source)

            if _coconut_match_check_12:  #364 (line in Coconut source)
                token = _coconut_match_set_name_token  #364 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #364 (line in Coconut source)

                return [(float(token.lower().replace("infinity", "inf")), rest),]  #365 (line in Coconut source)

        if not _coconut_match_check_12:  #367 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #367 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("token" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #367 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #367 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("token")  #367 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #367 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_74  #367 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_75  #367 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_76  #367 (line in Coconut source)
                if not _coconut_match_kwargs:  #367 (line in Coconut source)
                    _coconut_match_check_12 = True  #367 (line in Coconut source)
            if _coconut_match_check_12:  #367 (line in Coconut source)
                d = _coconut_match_set_name_d  #367 (line in Coconut source)
                token = _coconut_match_set_name_token  #367 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #367 (line in Coconut source)

                return next(filter(bool, (  #367 (line in Coconut source)
                    [r for con in cons for r in _read_constructor(d, con, rest)]  #368 (line in Coconut source)
                    for cons in _constructors_named(token))), [])  #369 (line in Coconut source)



        if _coconut_match_check_12 is False:  #341 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_token', _coconut_match_args, _coconut_match_kwargs)  #341 (line in Coconut source)




def _read_atom(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #373 (line in Coconut source)
    return [r for token, rest in lex(s) for r in _read_token(d, token, rest)]  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_atom)  #373 (line in Coconut source)


if TYPE_CHECKING:  #377 (line in Coconut source)
    def _read_operators(d: int, x: T.Any, t: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #377 (line in Coconut source)
        """Read any operators (%, :+, and infix constructors) that follow x."""  #377 (line in Coconut source)

        _coconut_case_item_16 = x  #380 (line in Coconut source)
        if _coconut.bool():  #380 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_16, int)  #380 (line in Coconut source)
            _coconut_case_x_6 = _coconut_case_item_16  #380 (line in Coconut source)
            if d <= 7 and _after(["%",], t):  #380 (line in Coconut source)
                return [(_Fraction(_coconut_case_x_6, y), v)  #381 (line in Coconut source)
                    for u in _after(["%",], t)  #382 (line in Coconut source)
                    for y, v in _read_atom(8, u)  #383 (line in Coconut source)
                    if (isinstance)(y, int)]  #384 (line in Coconut source)
        _coconut_case_item_17 = x  #386 (line in Coconut source)
        if _coconut.bool():  #386 (line in Coconut source)
            _coconut_case_x_7 = _coconut_sentinel  #386 (line in Coconut source)
            if d <= 6 and _after([":+",], t):  #386 (line in Coconut source)
                return [(complex(_coconut_case_x_7, y), v)  #387 (line in Coconut source)
                    for u in _after([":+",], t)  #388 (line in Coconut source)
                    for y, v in _reads_prec(7, u)  #389 (line in Coconut source)
                    if (isinstance)(y, (int, float))]  #390 (line in Coconut source)
        _coconut_case_x_8 = _coconut_sentinel  #392 (line in Coconut source)
        return (next)((  #392 (line in Coconut source)
            [(con(_coconut_case_x_8, y), v) for u in after_op for y, v in _reads_prec(prec + 1, u)]  #393 (line in Coconut source)
            for op, (prec, con) in readable_infix_constructors.items()  #394 (line in Coconut source)
            if d <= prec  #395 (line in Coconut source)
            for after_op in (_after([op,], t),)  #396 (line in Coconut source)
            if after_op), [(_coconut_case_x_8, t),])  #397 (line in Coconut source)


else:  #377 (line in Coconut source)
    @_coconut_match_params('0 d, x, t', {"d": 'int', "x": 'T.Any', "t": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #377 (line in Coconut source)
    def _read_operators(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #377 (line in Coconut source)
        """Read any operators (%, :+, and infix constructors) that follow x."""  #377 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #377 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #377 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #377 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #377 (line in Coconut source)
        if not _coconut_match_check_13:  #380 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #380 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("t" in _coconut_match_kwargs)):  #380 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #380 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #380 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t")  #380 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_77  #380 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_79  #380 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_78, int):  #380 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_78  #380 (line in Coconut source)
                    if not _coconut_match_kwargs:  #380 (line in Coconut source)
                        _coconut_match_check_13 = True  #380 (line in Coconut source)
            if _coconut_match_check_13:  #380 (line in Coconut source)
                d = _coconut_match_set_name_d  #380 (line in Coconut source)
                x = _coconut_match_set_name_x  #380 (line in Coconut source)
                t = _coconut_match_set_name_t  #380 (line in Coconut source)
                if d <= 7 and _after(["%",], t):  #380 (line in Coconut source)

                    return [(_Fraction(x, y), v)  #381 (line in Coconut source)
                        for u in _after(["%",], t)  #382 (line in Coconut source)
                        for y, v in _read_atom(8, u)  #383 (line in Coconut source)
                        if (isinstance)(y, int)]  #384 (line in Coconut source)
                else:  #380 (line in Coconut source)
                    _coconut_match_check_13 = False  #380 (line in Coconut source)

        if not _coconut_match_check_13:  #386 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #386 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("t" in _coconut_match_kwargs)):  #386 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #386 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #386 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t")  #386 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_80  #386 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_82  #386 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_81, (int, float)):  #386 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_81  #386 (line in Coconut source)
                    if not _coconut_match_kwargs:  #386 (line in Coconut source)
                        _coconut_match_check_13 = True  #386 (line in Coconut source)
            if _coconut_match_check_13:  #386 (line in Coconut source)
                d = _coconut_match_set_name_d  #386 (line in Coconut source)
                x = _coconut_match_set_name_x  #386 (line in Coconut source)
                t = _coconut_match_set_name_t  #386 (line in Coconut source)
                if d <= 6 and _after([":+",], t):  #386 (line in Coconut source)

                    return [(complex(x, y), v)  #387 (line in Coconut source)
                        for u in _after([":+",], t)  #388 (line in Coconut source)
                        for y, v in _reads_prec(7, u)  #389 (line in Coconut source)
                        if (isinstance)(y, (int, float))]  #390 (line in Coconut source)
                else:  #386 (line in Coconut source)
                    _coconut_match_check_13 = False  #386 (line in Coconut source)

        if not _coconut_match_check_13:  #392 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #392 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("t" in _coconut_match_kwargs)):  #392 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #392 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #392 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t")  #392 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_83  #392 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_84  #392 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_85  #392 (line in Coconut source)
                if not _coconut_match_kwargs:  #392 (line in Coconut source)
                    _coconut_match_check_13 = True  #392 (line in Coconut source)
            if _coconut_match_check_13:  #392 (line in Coconut source)
                d = _coconut_match_set_name_d  #392 (line in Coconut source)
                x = _coconut_match_set_name_x  #392 (line in Coconut source)
                t = _coconut_match_set_name_t  #392 (line in Coconut source)

                return (next)((  #398 (line in Coconut source)
                    [(con(x, y), v) for u in after_op for y, v in _reads_prec(prec + 1, u)]  #393 (line in Coconut source)
                    for op, (prec, con) in readable_infix_constructors.items()  #394 (line in Coconut source)
                    if d <= prec  #395 (line in Coconut source)
                    for after_op in (_after([op,], t),)  #396 (line in Coconut source)
                    if after_op), [(x, t),])  #397 (line in Coconut source)



        if _coconut_match_check_13 is False:  #377 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_operators', _coconut_match_args, _coconut_match_kwargs)  #377 (line in Coconut source)




def _reads_prec(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #401 (line in Coconut source)
    """readsPrec, whose dicts and sets still know the lists that they were read from."""  #402 (line in Coconut source)
    return (  #403 (line in Coconut source)
        [r for x, t in _read_atom(d, s) for r in _read_operators(d, x, t)]  #404 (line in Coconut source)
        or [  #405 (line in Coconut source)
            (x, v)  #406 (line in Coconut source)
            for t in _after(["(",], s)  #407 (line in Coconut source)
            for x, u in _reads_prec(0, t)  #408 (line in Coconut source)
            for v in _after([")",], u)])  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reads_prec)  #401 (line in Coconut source)


@_coconut_tco  #414 (line in Coconut source)
def readsPrec(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #414 (line in Coconut source)
    """
    readsPrec :: Read a => Int -> ReadS a
    -- d is the operator precedence of the enclosing context (0-11)
    """  #418 (line in Coconut source)
    if "fromList" in s:  #421 (line in Coconut source)
        return [(_plain(x), t) for x, t in _reads_prec(d, s)]  #420 (line in Coconut source)
    return _coconut_tail_call_of(_reads_prec)(d, s)  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readsPrec)  #414 (line in Coconut source)


@_coconut_tco  #426 (line in Coconut source)
def reads(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #426 (line in Coconut source)
    """
    reads :: Read a => ReadS a
    """  #429 (line in Coconut source)
    return _coconut_tail_call_of(readsPrec)(0, s)  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reads)  #426 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #433 (line in Coconut source)

def readParen(mandatory: bool, g: ReadS[_coconut_typevar_A_1]) -> ReadS[_coconut_typevar_A_1]:  #433 (line in Coconut source)
    """
    readParen :: Bool -> ReadS a -> ReadS a
    -- readParen(True, g) reads what g reads inside of mandatory parentheses,
    --  and readParen(False, g) inside of optional ones
    """  #438 (line in Coconut source)

    def optional(r: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_1, str])]:  #440 (line in Coconut source)
        return list(g(r)) + list(mandatory_(r))  #441 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(optional, None, lambda: {"str": lambda: str, "_coconut": lambda: _coconut, "_coconut_typevar_A_1": lambda: _coconut_typevar_A_1})  #440 (line in Coconut source)


    def mandatory_(r: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_1, str])]:  #443 (line in Coconut source)
        return [  #444 (line in Coconut source)
            (x, v)  #445 (line in Coconut source)
            for s in _after(["(",], r)  #446 (line in Coconut source)
            for x, t in optional(s)  #447 (line in Coconut source)
            for v in _after([")",], t)]  #448 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(mandatory_, None, lambda: {"str": lambda: str, "_coconut": lambda: _coconut, "_coconut_typevar_A_1": lambda: _coconut_typevar_A_1})  #443 (line in Coconut source)


    return mandatory_ if mandatory else optional  #451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readParen)  #433 (line in Coconut source)


def readList(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]:  #454 (line in Coconut source)
    """
    readList :: Read a => ReadS [a]
    """  #457 (line in Coconut source)
    return [r for r in reads(s) if (isinstance)(r[0], list)]  #458 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readList)  #454 (line in Coconut source)


def _mismatch(x: T.Any, typ: T.Any) -> T.Never:  #461 (line in Coconut source)
    raise ValueError(  #462 (line in Coconut source)
        f"Prelude.read: no parse (expected {getattr(typ, '__name__', typ)} but got {x!r})")  #463 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mismatch)  #461 (line in Coconut source)


@_coconut_tco  #467 (line in Coconut source)
def _convert(x: T.Any, typ: T.Any) -> T.Any:  #467 (line in Coconut source)
    """What was read as x, as a typ."""  #468 (line in Coconut source)
    if typ is None:  #469 (line in Coconut source)
        return _coconut_tail_call_of(_plain)(x)  #470 (line in Coconut source)
    origin, args = type_parts(typ)  #471 (line in Coconut source)
    return _coconut_tail_call_of(_convert_to)(x, origin, args, typ)  #472 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_convert)  #467 (line in Coconut source)


def _is_kind(origin: T.Any, kinds: T.Any) -> bool:  #475 (line in Coconut source)
    return (isinstance)(origin, type) and (issubclass)(origin, kinds)  #476 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_kind)  #475 (line in Coconut source)


if TYPE_CHECKING:  #479 (line in Coconut source)
    @_coconut_tco  #479 (line in Coconut source)
    def _convert_to(x: T.Any, origin: T.Any, args: T.Tuple[T.Any, ...], typ: T.Any) -> T.Any:  #479 (line in Coconut source)
        """_convert, for a type with this origin and these arguments."""  #479 (line in Coconut source)

        if _coconut.bool():  #482 (line in Coconut source)
            return _plain(x)  #482 (line in Coconut source)
        _coconut_case_item_18 = x  #483 (line in Coconut source)
        if _coconut.bool():  #488 (line in Coconut source)
            _coconut_case_x_9 = _coconut_sentinel  #483 (line in Coconut source)
            _coconut_case_origin_0 = origin  #488 (line in Coconut source)
            if (defines)(_coconut_case_origin_0, "__fromList__"):  #488 (line in Coconut source)
                _coconut_where_elem_0 = tuple[args] if len(args) > 1 else args[0] if args else None  # type: ignore  #491 (line in Coconut source)
                # (going through repr takes a float as the number that was written)
                return method(_coconut_case_origin_0, "__fromList__")([_convert(y, _coconut_where_elem_0) for y in _coconut_case_x_9.listed])  #490 (line in Coconut source)

        _coconut_case_item_19 = x  #493 (line in Coconut source)
        if _coconut.bool():  #498 (line in Coconut source)
            _coconut_case_x_10 = _coconut_case_origin_1 = _coconut_sentinel  #493 (line in Coconut source)
            if (defines)(_coconut_case_origin_1, "__fromRational__"):  #498 (line in Coconut source)
                return method(_coconut_case_origin_1, "__fromRational__")(_Fraction(repr(_coconut_case_x_10)))  #500 (line in Coconut source)
        if _coconut.bool():  #501 (line in Coconut source)
            _coconut_case_x_11 = _coconut_sentinel  #501 (line in Coconut source)
            return _convert_to_any(_coconut_case_x_11, args, typ)  #501 (line in Coconut source)
        _coconut_case_item_20 = x  #502 (line in Coconut source)
        if _coconut.bool():  #503 (line in Coconut source)
            _coconut_case_x_12 = _coconut_case_origin_2 = _coconut_sentinel  #502 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_20, bool)  #503 (line in Coconut source)
            _coconut_case_typ_0 = typ  #507 (line in Coconut source)
            if _coconut_case_origin_2 in (int, float, complex):  #507 (line in Coconut source)
                return _mismatch(_coconut_case_x_12, _coconut_case_typ_0)  #508 (line in Coconut source)
        _coconut_case_item_21 = x  #509 (line in Coconut source)
        if _coconut.bool():  #510 (line in Coconut source)
            _coconut_case_x_13 = _coconut_case_origin_3 = _coconut_sentinel  #509 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_21, int)  #510 (line in Coconut source)
            if _is_kind(_coconut_case_origin_3, (float, _Fraction)):  #514 (line in Coconut source)
                return _coconut_case_origin_3(_coconut_case_x_13)  #514 (line in Coconut source)
        _coconut_case_item_22 = x  #516 (line in Coconut source)
        if _coconut.bool():  #521 (line in Coconut source)
            _coconut_case_x_14 = _coconut_case_origin_4 = _coconut_sentinel  #516 (line in Coconut source)
            if _is_kind(_coconut_case_origin_4, complex):  #521 (line in Coconut source)
                return complex(_coconut_case_x_14)  #521 (line in Coconut source)
        _coconut_case_item_23 = x  #523 (line in Coconut source)
        if _coconut.bool():  #527 (line in Coconut source)
            _coconut_case_x_15 = _coconut_case_origin_5 = _coconut_sentinel  #523 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_23, int)  #527 (line in Coconut source)
            _coconut_case_typ_1 = typ  #527 (line in Coconut source)
            if _is_kind(_coconut_case_origin_5, int) and _coconut_case_origin_5 not in (int, bool):  #528 (line in Coconut source)
                try:  #530 (line in Coconut source)
                    return _coconut_case_origin_5(_coconut_case_x_15)  #531 (line in Coconut source)
                except (ArithmeticError, ValueError):  #532 (line in Coconut source)
                    _mismatch(_coconut_case_x_15, _coconut_case_typ_1)  #533 (line in Coconut source)
                # (bytes are shown as a string of characters up to 255, as in Haskell)

                return None  #523 (line in Coconut source)
        _coconut_case_item_24 = x  #535 (line in Coconut source)
        if _coconut.bool():  #535 (line in Coconut source)
            _coconut_case_origin_6 = _coconut_sentinel  #535 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_24, str)  #535 (line in Coconut source)
            _coconut_case_x_16 = _coconut_case_item_24  #535 (line in Coconut source)
            _coconut_case_typ_2 = typ  #535 (line in Coconut source)
            if _is_kind(_coconut_case_origin_6, (bytes, bytearray)):  #535 (line in Coconut source)
                return _coconut_case_origin_6(_coconut_case_x_16, "latin-1") if all((ord(c) < 256 for c in _coconut_case_x_16)) else _mismatch(_coconut_case_x_16, _coconut_case_typ_2)  #536 (line in Coconut source)
        # Python has several types for what Haskell would write as a list
        _coconut_case_item_25 = origin  #538 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #538 (line in Coconut source)
        _coconut_case_item_26 = args  #538 (line in Coconut source)
        if _coconut.bool():  #538 (line in Coconut source)
            _coconut_case_x_17 = _coconut_sentinel  #538 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_26, _coconut.abc.Sequence)  #538 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_26) == 2  #538 (line in Coconut source)
            _coconut_case_item_27 = _coconut_case_item_26[1]  # pyright: ignore[reportGeneralTypeIssues]  #538 (line in Coconut source)
            _coconut_case_elem_0 = _coconut_case_item_26[0]  # pyright: ignore[reportGeneralTypeIssues]  #538 (line in Coconut source)
            if type(_coconut_case_x_17) in (list, tuple):  #543 (line in Coconut source)
                return tuple((_convert(y, _coconut_case_elem_0) for y in _coconut_case_x_17))  #544 (line in Coconut source)
        _coconut_case_item_28 = origin  #545 (line in Coconut source)
        if _coconut.bool():  #545 (line in Coconut source)
            _coconut_case_x_18 = _coconut_case_args_0 = _coconut_sentinel  #545 (line in Coconut source)
            _coconut_case_typ_3 = typ  #545 (line in Coconut source)
            if type(_coconut_case_x_18) is tuple and _coconut_case_args_0 and _coconut_case_args_0[-1] is not ...:  #545 (line in Coconut source)
                return tuple(map(_convert, _coconut_case_x_18, _coconut_case_args_0)) if len(_coconut_case_x_18) == len(_coconut_case_args_0) else _mismatch(_coconut_case_x_18, _coconut_case_typ_3)  #546 (line in Coconut source)
        _coconut_case_item_29 = x  #547 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #547 (line in Coconut source)
        _coconut_case_item_30 = args  #547 (line in Coconut source)
        if _coconut.bool():  #547 (line in Coconut source)
            _coconut_case_origin_7 = _coconut_sentinel  #547 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_29, list)  #547 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_30, _coconut.abc.Sequence)  #547 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_30) == 1  #547 (line in Coconut source)
            _coconut_case_x_19 = _coconut_case_item_29  #547 (line in Coconut source)
            _coconut_case_elem_1 = _coconut_case_item_30[0]  # pyright: ignore[reportGeneralTypeIssues]  #547 (line in Coconut source)
            if _is_kind(list, _coconut_case_origin_7):  #552 (line in Coconut source)
                return [_convert(y, _coconut_case_elem_1) for y in _coconut_case_x_19]  #553 (line in Coconut source)
        # (the items of a set of pairs look like those of a dict)
        _coconut_case_item_31 = x  #555 (line in Coconut source)
        if _coconut.bool():  #560 (line in Coconut source)
            _coconut_case_x_20 = _coconut_case_origin_8 = _coconut_case_args_1 = _coconut_sentinel  #555 (line in Coconut source)
            if _is_kind(_coconut_case_origin_8, _Set):  #560 (line in Coconut source)
                return (  #562 (line in Coconut source)
                    (frozenset if _coconut_case_origin_8 is frozenset else ident))(  #563 (line in Coconut source)
                    {_convert(y, elem) for y in _coconut_case_x_20.listed for elem in _coconut_case_args_1 or (None,)})  #562 (line in Coconut source)
        _coconut_case_item_32 = x  #565 (line in Coconut source)
        if _coconut.bool():  #565 (line in Coconut source)
            _coconut_case_x_21 = _coconut_case_origin_9 = _coconut_case_args_2 = _coconut_sentinel  #565 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_32, dict)  #565 (line in Coconut source)
            if _is_kind(_coconut_case_origin_9, _Mapping):  #565 (line in Coconut source)
                _coconut_where_key_0, _coconut_where_value_0 = _coconut_case_args_2 or (None, None)  #569 (line in Coconut source)
                return (  #566 (line in Coconut source)
                    (frozendict if _coconut_case_origin_9 is frozendict else ident))(  #567 (line in Coconut source)
                    {_convert(k, _coconut_where_key_0): _convert(v, _coconut_where_value_0) for k, v in _coconut_case_x_21.items()})  #566 (line in Coconut source)

        _coconut_case_x_22 = _coconut_case_origin_10 = _coconut_case_args_3 = _coconut_sentinel  #570 (line in Coconut source)
        if (hasattr)(_coconut_case_x_22, "_fields") and _is_kind(type(_coconut_case_x_22), _coconut_case_origin_10):  #570 (line in Coconut source)
            return type(_coconut_case_x_22)(  #571 (line in Coconut source)
                *map(_convert, tuple.__iter__(_coconut_case_x_22), _types_of_fields(type(_coconut_case_x_22), _coconut_case_args_3, _coconut_case_origin_10)))  #572 (line in Coconut source)
        _coconut_case_item_33 = origin  #574 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(type, _coconut.typing.cast(type, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #574 (line in Coconut source)
        if _coconut.bool():  #578 (line in Coconut source)
            _coconut_case_x_23 = _coconut_case_origin_11 = _coconut_sentinel  #574 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_33, _coconut_case_instance_2)  #578 (line in Coconut source)
            _coconut_case_typ_4 = typ  #578 (line in Coconut source)
            if not getattr(_coconut_case_origin_11, "_is_protocol", False):  #579 (line in Coconut source)
                return _coconut_case_x_23 if (isinstance)(_coconut_case_x_23, _coconut_case_origin_11) else _mismatch(_coconut_case_x_23, _coconut_case_typ_4)  #581 (line in Coconut source)
        # a type variable, or something else that a value can't be checked against
        _coconut_case_x_24 = _coconut_sentinel  #583 (line in Coconut source)
        return _plain(_coconut_case_x_24)  #583 (line in Coconut source)


else:  #479 (line in Coconut source)
    @_coconut_tco  #479 (line in Coconut source)
    @_coconut_match_params('0 x, origin, args, typ', {"x": 'T.Any', "origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "typ": 'T.Any', "return": 'T.Any'})  #479 (line in Coconut source)
    def _convert_to(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #479 (line in Coconut source)
        """_convert, for a type with this origin and these arguments."""  #479 (line in Coconut source)

        _coconut_match_check_14 = False  # type: _coconut.bool  #479 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #479 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #479 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #479 (line in Coconut source)
        if not _coconut_match_check_14:  #482 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs):  #482 (line in Coconut source)
                if _coconut_match_args[1] == T.Any:  #482 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #482 (line in Coconut source)
                    if not _coconut_match_kwargs:  #482 (line in Coconut source)
                        _coconut_match_check_14 = True  #482 (line in Coconut source)
            if _coconut_match_check_14:  #482 (line in Coconut source)
                x = _coconut_match_set_name_x  #482 (line in Coconut source)

                return _coconut_tail_call_of(_plain)(x)  #482 (line in Coconut source)

        if not _coconut_match_check_14:  #483 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #483 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (_ListedDict, _ListedSet)):  #483 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #483 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #483 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[2]  #483 (line in Coconut source)
                    if not _coconut_match_kwargs:  #483 (line in Coconut source)
                        _coconut_match_check_14 = True  #483 (line in Coconut source)
            if _coconut_match_check_14:  #483 (line in Coconut source)
                x = _coconut_match_set_name_x  #483 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #483 (line in Coconut source)
                args = _coconut_match_set_name_args  #483 (line in Coconut source)
                if (defines)(origin, "__fromList__"):  #488 (line in Coconut source)

                    _coconut_where_elem_0 = tuple[args] if len(args) > 1 else args[0] if args else None  # type: ignore  #491 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__fromList__"))([_convert(y, _coconut_where_elem_0) for y in x.listed])  #490 (line in Coconut source)

                else:  #488 (line in Coconut source)
                    _coconut_match_check_14 = False  #483 (line in Coconut source)

        if not _coconut_match_check_14:  #493 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #493 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (int, float)):  #493 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #493 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #493 (line in Coconut source)
                    if not _coconut_match_kwargs:  #493 (line in Coconut source)
                        _coconut_match_check_14 = True  #493 (line in Coconut source)
            if _coconut_match_check_14:  #493 (line in Coconut source)
                x = _coconut_match_set_name_x  #493 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #493 (line in Coconut source)
                if (defines)(origin, "__fromRational__"):  #498 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__fromRational__"))(_Fraction(repr(x)))  #500 (line in Coconut source)
                else:  #498 (line in Coconut source)
                    _coconut_match_check_14 = False  #493 (line in Coconut source)

        if not _coconut_match_check_14:  #501 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #501 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("x" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("typ" in _coconut_match_kwargs)):  #501 (line in Coconut source)
                if _coconut_match_args[1] == T.Union:  #501 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #501 (line in Coconut source)
                    _coconut_match_temp_86 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #501 (line in Coconut source)
                    _coconut_match_temp_87 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("typ")  #501 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_86  #501 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_match_temp_87  #501 (line in Coconut source)
                    if not _coconut_match_kwargs:  #501 (line in Coconut source)
                        _coconut_match_check_14 = True  #501 (line in Coconut source)
            if _coconut_match_check_14:  #501 (line in Coconut source)
                x = _coconut_match_set_name_x  #501 (line in Coconut source)
                args = _coconut_match_set_name_args  #501 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #501 (line in Coconut source)

                return _coconut_tail_call_of(_convert_to_any)(x, args, typ)  #501 (line in Coconut source)

        if not _coconut_match_check_14:  #502 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #502 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("typ" in _coconut_match_kwargs)):  #502 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], bool):  #502 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #502 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #502 (line in Coconut source)
                    _coconut_match_temp_88 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("typ")  #502 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_match_temp_88  #502 (line in Coconut source)
                    if not _coconut_match_kwargs:  #502 (line in Coconut source)
                        _coconut_match_check_14 = True  #502 (line in Coconut source)
            if _coconut_match_check_14:  #502 (line in Coconut source)
                x = _coconut_match_set_name_x  #502 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #502 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #502 (line in Coconut source)
                if origin in (int, float, complex):  #507 (line in Coconut source)

                    return _coconut_tail_call_of(_mismatch)(x, typ)  #508 (line in Coconut source)
                else:  #507 (line in Coconut source)
                    _coconut_match_check_14 = False  #502 (line in Coconut source)

        if not _coconut_match_check_14:  #509 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #509 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #509 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], int):  #509 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #509 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #509 (line in Coconut source)
                    if not _coconut_match_kwargs:  #509 (line in Coconut source)
                        _coconut_match_check_14 = True  #509 (line in Coconut source)
            if _coconut_match_check_14:  #509 (line in Coconut source)
                x = _coconut_match_set_name_x  #509 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #509 (line in Coconut source)
                if _is_kind(origin, (float, _Fraction)):  #514 (line in Coconut source)

                    return _coconut_tail_call_of(origin)(x)  #514 (line in Coconut source)
                else:  #514 (line in Coconut source)
                    _coconut_match_check_14 = False  #509 (line in Coconut source)

        if not _coconut_match_check_14:  #516 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #516 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #516 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (int, float)):  #516 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #516 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #516 (line in Coconut source)
                    if not _coconut_match_kwargs:  #516 (line in Coconut source)
                        _coconut_match_check_14 = True  #516 (line in Coconut source)
            if _coconut_match_check_14:  #516 (line in Coconut source)
                x = _coconut_match_set_name_x  #516 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #516 (line in Coconut source)
                if _is_kind(origin, complex):  #521 (line in Coconut source)

                    return _coconut_tail_call_of(complex)(x)  #521 (line in Coconut source)
                else:  #521 (line in Coconut source)
                    _coconut_match_check_14 = False  #516 (line in Coconut source)

        if not _coconut_match_check_14:  #523 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #523 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("typ" in _coconut_match_kwargs)):  #523 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], int):  #523 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #523 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #523 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("typ")  #523 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_match_temp_89  #523 (line in Coconut source)
                    if not _coconut_match_kwargs:  #523 (line in Coconut source)
                        _coconut_match_check_14 = True  #523 (line in Coconut source)
            if _coconut_match_check_14:  #523 (line in Coconut source)
                x = _coconut_match_set_name_x  #523 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #523 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #523 (line in Coconut source)
                if _is_kind(origin, int) and origin not in (int, bool):  #528 (line in Coconut source)

                    try:  #530 (line in Coconut source)
                        return origin(x)  #531 (line in Coconut source)
                    except (ArithmeticError, ValueError):  #532 (line in Coconut source)
                        _mismatch(x, typ)  #533 (line in Coconut source)

                else:  #528 (line in Coconut source)
                    _coconut_match_check_14 = False  #523 (line in Coconut source)

        if not _coconut_match_check_14:  #535 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #535 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("typ" in _coconut_match_kwargs)):  #535 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], str):  #535 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #535 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #535 (line in Coconut source)
                    _coconut_match_temp_90 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("typ")  #535 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_match_temp_90  #535 (line in Coconut source)
                    if not _coconut_match_kwargs:  #535 (line in Coconut source)
                        _coconut_match_check_14 = True  #535 (line in Coconut source)
            if _coconut_match_check_14:  #535 (line in Coconut source)
                x = _coconut_match_set_name_x  #535 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #535 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #535 (line in Coconut source)
                if _is_kind(origin, (bytes, bytearray)):  #535 (line in Coconut source)

                    if all((ord(c) < 256 for c in x)):  #536 (line in Coconut source)
                        return _coconut_tail_call_of(origin)(x, "latin-1")  #536 (line in Coconut source)
                    return _coconut_tail_call_of(_mismatch)(x, typ)  #536 (line in Coconut source)

                else:  #535 (line in Coconut source)
                    _coconut_match_check_14 = False  #535 (line in Coconut source)

        if not _coconut_match_check_14:  #538 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #538 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs):  #538 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #538 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #538 (line in Coconut source)
                    _coconut_match_temp_91 = _coconut_match_args[2]  #538 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_91, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_91, _coconut.list) or _coconut.isinstance(_coconut_match_temp_91, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_91) == 2):  #538 (line in Coconut source)
                        _coconut_match_set_name_elem = _coconut_match_temp_91[0]  #538 (line in Coconut source)
                        if _coconut_match_temp_91[1] == ...:  #538 (line in Coconut source)
                            if not _coconut_match_kwargs:  #538 (line in Coconut source)
                                _coconut_match_check_14 = True  #538 (line in Coconut source)
            if _coconut_match_check_14:  #538 (line in Coconut source)
                x = _coconut_match_set_name_x  #538 (line in Coconut source)
                elem = _coconut_match_set_name_elem  #538 (line in Coconut source)
                if type(x) in (list, tuple):  #543 (line in Coconut source)
                    if _coconut_match_check_14 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_91, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_91, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_91, _coconut.str_like_types)):  #538 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(x, ==tuple, (elem, ==...), _, if type(x) in (list, tuple))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #538 (line in Coconut source)

                    return tuple((_convert(y, elem) for y in x))  #544 (line in Coconut source)
                else:  #543 (line in Coconut source)
                    _coconut_match_check_14 = False  #538 (line in Coconut source)

        if not _coconut_match_check_14:  #545 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #545 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("x" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("typ" in _coconut_match_kwargs)):  #545 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #545 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #545 (line in Coconut source)
                    _coconut_match_temp_92 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #545 (line in Coconut source)
                    _coconut_match_temp_93 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("typ")  #545 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_92  #545 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_match_temp_93  #545 (line in Coconut source)
                    if not _coconut_match_kwargs:  #545 (line in Coconut source)
                        _coconut_match_check_14 = True  #545 (line in Coconut source)
            if _coconut_match_check_14:  #545 (line in Coconut source)
                x = _coconut_match_set_name_x  #545 (line in Coconut source)
                args = _coconut_match_set_name_args  #545 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #545 (line in Coconut source)
                if type(x) is tuple and args and args[-1] is not ...:  #545 (line in Coconut source)

                    if len(x) == len(args):  #546 (line in Coconut source)
                        return tuple(map(_convert, x, args))  #546 (line in Coconut source)
                    return _coconut_tail_call_of(_mismatch)(x, typ)  #546 (line in Coconut source)
                else:  #545 (line in Coconut source)
                    _coconut_match_check_14 = False  #545 (line in Coconut source)

        if not _coconut_match_check_14:  #547 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #547 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #547 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], list):  #547 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #547 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #547 (line in Coconut source)
                    _coconut_match_temp_94 = _coconut_match_args[2]  #547 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_94, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_94, _coconut.list) or _coconut.isinstance(_coconut_match_temp_94, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_94) == 1):  #547 (line in Coconut source)
                        _coconut_match_set_name_elem = _coconut_match_temp_94[0]  #547 (line in Coconut source)
                        if not _coconut_match_kwargs:  #547 (line in Coconut source)
                            _coconut_match_check_14 = True  #547 (line in Coconut source)
            if _coconut_match_check_14:  #547 (line in Coconut source)
                x = _coconut_match_set_name_x  #547 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #547 (line in Coconut source)
                elem = _coconut_match_set_name_elem  #547 (line in Coconut source)
                if _is_kind(list, origin):  #552 (line in Coconut source)
                    if _coconut_match_check_14 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_94, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_94, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_94, _coconut.str_like_types)):  #547 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(x `isinstance` list, origin, (elem,), _, if _is_kind(list, origin))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #547 (line in Coconut source)

                    return [_convert(y, elem) for y in x]  #553 (line in Coconut source)

                else:  #552 (line in Coconut source)
                    _coconut_match_check_14 = False  #547 (line in Coconut source)

        if not _coconut_match_check_14:  #555 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #555 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #555 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (_ListedDict, _ListedSet)):  #555 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #555 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #555 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[2]  #555 (line in Coconut source)
                    if not _coconut_match_kwargs:  #555 (line in Coconut source)
                        _coconut_match_check_14 = True  #555 (line in Coconut source)
            if _coconut_match_check_14:  #555 (line in Coconut source)
                x = _coconut_match_set_name_x  #555 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #555 (line in Coconut source)
                args = _coconut_match_set_name_args  #555 (line in Coconut source)
                if _is_kind(origin, _Set):  #560 (line in Coconut source)

                    return _coconut_tail_call_of(((frozenset if origin is frozenset else ident)))(  #563 (line in Coconut source)
                        {_convert(y, elem) for y in x.listed for elem in args or (None,)})  #562 (line in Coconut source)
                else:  #560 (line in Coconut source)
                    _coconut_match_check_14 = False  #555 (line in Coconut source)

        if not _coconut_match_check_14:  #565 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #565 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #565 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], dict):  #565 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #565 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #565 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[2]  #565 (line in Coconut source)
                    if not _coconut_match_kwargs:  #565 (line in Coconut source)
                        _coconut_match_check_14 = True  #565 (line in Coconut source)
            if _coconut_match_check_14:  #565 (line in Coconut source)
                x = _coconut_match_set_name_x  #565 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #565 (line in Coconut source)
                args = _coconut_match_set_name_args  #565 (line in Coconut source)
                if _is_kind(origin, _Mapping):  #565 (line in Coconut source)

                    _coconut_where_key_0, _coconut_where_value_0 = args or (None, None)  #569 (line in Coconut source)
                    return _coconut_tail_call_of(((frozendict if origin is frozendict else ident)))(  #567 (line in Coconut source)
                        {_convert(k, _coconut_where_key_0): _convert(v, _coconut_where_value_0) for k, v in x.items()})  #566 (line in Coconut source)

                else:  #565 (line in Coconut source)
                    _coconut_match_check_14 = False  #565 (line in Coconut source)

        if not _coconut_match_check_14:  #570 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #570 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #570 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #570 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #570 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[2]  #570 (line in Coconut source)
                if not _coconut_match_kwargs:  #570 (line in Coconut source)
                    _coconut_match_check_14 = True  #570 (line in Coconut source)
            if _coconut_match_check_14:  #570 (line in Coconut source)
                x = _coconut_match_set_name_x  #570 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #570 (line in Coconut source)
                args = _coconut_match_set_name_args  #570 (line in Coconut source)
                if (hasattr)(x, "_fields") and _is_kind(type(x), origin):  #570 (line in Coconut source)

                    return _coconut_tail_call_of(type(x))(  #571 (line in Coconut source)
                        *map(_convert, tuple.__iter__(x), _types_of_fields(type(x), args, origin)))  #572 (line in Coconut source)
                else:  #570 (line in Coconut source)
                    _coconut_match_check_14 = False  #570 (line in Coconut source)

        if not _coconut_match_check_14:  #574 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #574 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("typ" in _coconut_match_kwargs)):  #574 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #574 (line in Coconut source)
                _coconut_match_temp_95 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("typ")  #574 (line in Coconut source)
                if (isinstance)(_coconut_match_args[1], type):  #574 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #574 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_match_temp_95  #574 (line in Coconut source)
                    if not _coconut_match_kwargs:  #574 (line in Coconut source)
                        _coconut_match_check_14 = True  #574 (line in Coconut source)
            if _coconut_match_check_14:  #574 (line in Coconut source)
                x = _coconut_match_set_name_x  #574 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #574 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #574 (line in Coconut source)
                if not getattr(origin, "_is_protocol", False):  #579 (line in Coconut source)

                    if (isinstance)(x, origin):  #581 (line in Coconut source)
                        return x  #581 (line in Coconut source)
                    return _coconut_tail_call_of(_mismatch)(x, typ)  #581 (line in Coconut source)

                else:  #579 (line in Coconut source)
                    _coconut_match_check_14 = False  #574 (line in Coconut source)

        if not _coconut_match_check_14:  #583 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #583 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs):  #583 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #583 (line in Coconut source)
                if not _coconut_match_kwargs:  #583 (line in Coconut source)
                    _coconut_match_check_14 = True  #583 (line in Coconut source)
            if _coconut_match_check_14:  #583 (line in Coconut source)
                x = _coconut_match_set_name_x  #583 (line in Coconut source)

                return _coconut_tail_call_of(_plain)(x)  #583 (line in Coconut source)



        if _coconut_match_check_14 is False:  #479 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _convert_to', _coconut_match_args, _coconut_match_kwargs)  #479 (line in Coconut source)




def _convert_to_any(x: T.Any, types: T.Tuple[T.Any, ...], typ: T.Any) -> T.Any:  #586 (line in Coconut source)
    """What was read as x, as the type of a union that needs no conversion, or else as the first that fits."""  #587 (line in Coconut source)
    converted = [r.result for r in (safe_call(_convert, x, tp) for tp in types) if r]  #588 (line in Coconut source)
    if not converted:  #589 (line in Coconut source)
        _mismatch(x, typ)  #590 (line in Coconut source)
    return next((y for y in converted if type(y) is type(x) and y == x), converted[0])  #591 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_convert_to_any)  #586 (line in Coconut source)


def _types_of_fields(  #594 (line in Coconut source)
    cls: T.Any,  #595 (line in Coconut source)
    args: T.Tuple[T.Any, ...],  #596 (line in Coconut source)
    owner: T.Any  #597 (line in Coconut source)
    ) -> T.Tuple[T.Any, ...]:  #598 (line in Coconut source)
    """The types of cls's fields, or None for each if its annotations can't be resolved (as for a local type)."""  #599 (line in Coconut source)
    types = safe_call(field_types, cls, args, owner).result_or(None)  #600 (line in Coconut source)
    return (None,) * len(cls._fields) if types is None else tuple(types.values())  #601 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_types_of_fields)  #594 (line in Coconut source)


def _classes_in(typ: T.Any) -> T.List[T.Any]:  #604 (line in Coconut source)
    """The classes in a union, each once, without their arguments."""  #605 (line in Coconut source)
    return list(dict.fromkeys((type_parts(tp)[0] for tp in type_parts(typ)[1])))  #606 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_classes_in)  #604 (line in Coconut source)


if TYPE_CHECKING:  #609 (line in Coconut source)
    @_coconut_tco  #609 (line in Coconut source)
    def _reads_as(typ: T.Any, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #609 (line in Coconut source)
        """reads, for a type that might have a Read instance: its own __readsPrec__(d, s)."""  #609 (line in Coconut source)

        _coconut_case_typ_5 = typ  #612 (line in Coconut source)
        if _coconut_case_typ_5 is not None and (defines)(unalias(_coconut_case_typ_5), "__readsPrec__"):  #615 (line in Coconut source)
            return method(unalias(_coconut_case_typ_5), "__readsPrec__")(0, s)  #616 (line in Coconut source)
        # (a value of a union of such types is any that one of them can read)
        _coconut_case_typ_6 = _coconut_sentinel  #618 (line in Coconut source)
        if type_parts(_coconut_case_typ_6)[0] is T.Union and all(((defines)(cls, "__readsPrec__") for cls in _classes_in(_coconut_case_typ_6))):  #621 (line in Coconut source)
            return [found for cls in _classes_in(_coconut_case_typ_6) for found in _reads_as(cls, s)]  #623 (line in Coconut source)
        return _reads_prec(0, s)  #624 (line in Coconut source)


else:  #609 (line in Coconut source)
    @_coconut_tco  #609 (line in Coconut source)
    @_coconut_match_params('0 typ, s', {"typ": 'T.Any', "s": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #609 (line in Coconut source)
    def _reads_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #609 (line in Coconut source)
        """reads, for a type that might have a Read instance: its own __readsPrec__(d, s)."""  #609 (line in Coconut source)

        _coconut_match_check_15 = False  # type: _coconut.bool  #609 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #609 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #609 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #609 (line in Coconut source)
        if not _coconut_match_check_15:  #612 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #612 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("typ" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #612 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("typ")  #612 (line in Coconut source)
                _coconut_match_temp_97 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #612 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_match_temp_96  #612 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_97  #612 (line in Coconut source)
                if not _coconut_match_kwargs:  #612 (line in Coconut source)
                    _coconut_match_check_15 = True  #612 (line in Coconut source)
            if _coconut_match_check_15:  #612 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #612 (line in Coconut source)
                s = _coconut_match_set_name_s  #612 (line in Coconut source)
                if typ is not None and (defines)(unalias(typ), "__readsPrec__"):  #615 (line in Coconut source)

                    return _coconut_tail_call_of(method(unalias(typ), "__readsPrec__"))(0, s)  #616 (line in Coconut source)

                else:  #615 (line in Coconut source)
                    _coconut_match_check_15 = False  #612 (line in Coconut source)

        if not _coconut_match_check_15:  #618 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #618 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("typ" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #618 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("typ")  #618 (line in Coconut source)
                _coconut_match_temp_99 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #618 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_match_temp_98  #618 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_99  #618 (line in Coconut source)
                if not _coconut_match_kwargs:  #618 (line in Coconut source)
                    _coconut_match_check_15 = True  #618 (line in Coconut source)
            if _coconut_match_check_15:  #618 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #618 (line in Coconut source)
                s = _coconut_match_set_name_s  #618 (line in Coconut source)
                if type_parts(typ)[0] is T.Union and all(((defines)(cls, "__readsPrec__") for cls in _classes_in(typ))):  #621 (line in Coconut source)

                    return [found for cls in _classes_in(typ) for found in _reads_as(cls, s)]  #623 (line in Coconut source)
                else:  #621 (line in Coconut source)
                    _coconut_match_check_15 = False  #618 (line in Coconut source)

        if not _coconut_match_check_15:  #624 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #624 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #624 (line in Coconut source)
                _coconut_match_temp_100 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #624 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_100  #624 (line in Coconut source)
                if not _coconut_match_kwargs:  #624 (line in Coconut source)
                    _coconut_match_check_15 = True  #624 (line in Coconut source)
            if _coconut_match_check_15:  #624 (line in Coconut source)
                s = _coconut_match_set_name_s  #624 (line in Coconut source)

                return _coconut_tail_call_of(_reads_prec)(0, s)  #624 (line in Coconut source)



        if _coconut_match_check_15 is False:  #609 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _reads_as', _coconut_match_args, _coconut_match_kwargs)  #609 (line in Coconut source)




if TYPE_CHECKING:  #627 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #627 (line in Coconut source)
    @_coconut.typing.overload  #627 (line in Coconut source)
    @_coconut_tco  #627 (line in Coconut source)
    def read(s: str) -> T.Any:  #627 (line in Coconut source)
        """
    read :: Read a => String -> a
    -- read(s) parses s as Haskell syntax (see Read); read(s, T) also
    --  checks that the result is a T, converting the numbers and containers
    --  in it if necessary (e.g. read("1", float) == 1.0, and read("Just [1]",
    --  Maybe[T.List[float]]) == Just([1.0])). A type can read itself, with a static
    --  method __readsPrec__(d, s) that's a ReadS.
    """  #627 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #627 (line in Coconut source)
    @_coconut.typing.overload  #627 (line in Coconut source)
    @_coconut_tco  #627 (line in Coconut source)
    def read(s: str, typ: TypeForm[_coconut_typevar_A_2]) -> _coconut_typevar_A_2:  #627 (line in Coconut source)
        """
    read :: Read a => String -> a
    -- read(s) parses s as Haskell syntax (see Read); read(s, T) also
    --  checks that the result is a T, converting the numbers and containers
    --  in it if necessary (e.g. read("1", float) == 1.0, and read("Just [1]",
    --  Maybe[T.List[float]]) == Just([1.0])). A type can read itself, with a static
    --  method __readsPrec__(d, s) that's a ReadS.
    """  #627 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #627 (line in Coconut source)
    @_coconut_tco  #627 (line in Coconut source)
    def read(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #627 (line in Coconut source)
        """
    read :: Read a => String -> a
    -- read(s) parses s as Haskell syntax (see Read); read(s, T) also
    --  checks that the result is a T, converting the numbers and containers
    --  in it if necessary (e.g. read("1", float) == 1.0, and read("Just [1]",
    --  Maybe[T.List[float]]) == Just([1.0])). A type can read itself, with a static
    --  method __readsPrec__(d, s) that's a ReadS.
    """  #627 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #627 (line in Coconut source)
else:  #627 (line in Coconut source)
    @_coconut_tco  #627 (line in Coconut source)
    @_coconut_match_params('0 s, typ=None')  #627 (line in Coconut source)
    def read(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #627 (line in Coconut source)
        """
    read :: Read a => String -> a
    -- read(s) parses s as Haskell syntax (see Read); read(s, T) also
    --  checks that the result is a T, converting the numbers and containers
    --  in it if necessary (e.g. read("1", float) == 1.0, and read("Just [1]",
    --  Maybe[T.List[float]]) == Just([1.0])). A type can read itself, with a static
    --  method __readsPrec__(d, s) that's a ReadS.
    """  #627 (line in Coconut source)

        _coconut_match_check_16 = False  # type: _coconut.bool  #627 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #627 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #627 (line in Coconut source)
        if not _coconut_match_check_16:  #638 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "typ" in _coconut_match_kwargs)):  #638 (line in Coconut source)
                _coconut_match_temp_101 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #638 (line in Coconut source)
                _coconut_match_temp_102 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ") if "typ" in _coconut_match_kwargs else _coconut_sentinel  #638 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_101  #638 (line in Coconut source)
                if _coconut_match_temp_102 is _coconut_sentinel:  #638 (line in Coconut source)
                    _coconut_match_temp_102 = None  #638 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_match_temp_102  #638 (line in Coconut source)
                if not _coconut_match_kwargs:  #638 (line in Coconut source)
                    _coconut_match_check_16 = True  #638 (line in Coconut source)
            if _coconut_match_check_16:  #638 (line in Coconut source)
                s = _coconut_match_set_name_s  #638 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #638 (line in Coconut source)

                _coconut_case_match_to_0 = [x for x, t in _reads_as(typ, s) if lex(t) == [("", ""),]]  #639 (line in Coconut source)
                _coconut_case_match_check_0 = False  # type: _coconut.bool  #640 (line in Coconut source)
                if TYPE_CHECKING:  #640 (line in Coconut source)
                    _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #640 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #640 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #640 (line in Coconut source)
                    x = _coconut_sentinel  #640 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #640 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_case_match_to_0[0]  #640 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #640 (line in Coconut source)
                if _coconut_case_match_check_0:  #640 (line in Coconut source)
                    x = _coconut_match_set_name_x  #640 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #640 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [x]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #640 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #640 (line in Coconut source)
                    return _coconut_tail_call_of(_convert)(x, typ)  #641 (line in Coconut source)
                if _coconut_case_match_check_0 is False:  #642 (line in Coconut source)
                    if TYPE_CHECKING:  #642 (line in Coconut source)
                        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #642 (line in Coconut source)
                        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #642 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #642 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #642 (line in Coconut source)
                    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #642 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case []\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #642 (line in Coconut source)
                    if _coconut_case_match_check_0 is True:  #642 (line in Coconut source)
                        raise ValueError("Prelude.read: no parse")  #643 (line in Coconut source)
                if _coconut_case_match_check_0 is False:  #644 (line in Coconut source)
                    if TYPE_CHECKING:  #644 (line in Coconut source)
                        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #644 (line in Coconut source)
                    several = _coconut_case_match_to_0  #644 (line in Coconut source)
                    return _coconut_tail_call_of(_only)([  #645 (line in Coconut source)
                            r.result  #647 (line in Coconut source)
                            for r in (safe_call(_convert, x, typ) for x in several)  #648 (line in Coconut source)
                            if r])  #649 (line in Coconut source)



        if _coconut_match_check_16 is False:  #627 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def read[A]', _coconut_match_args, _coconut_match_kwargs)  #627 (line in Coconut source)




def _only(xs: T.List[T.Any]) -> T.Any:  #654 (line in Coconut source)
    """The one of several parses that's of the type that was asked for."""  #655 (line in Coconut source)
    if len(xs) != 1:  #656 (line in Coconut source)
        raise ValueError("Prelude.read: ambiguous parse")  #657 (line in Coconut source)
    return xs[0]  #658 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_only)  #654 (line in Coconut source)


__all__ = [  #661 (line in Coconut source)
    "Read",  #662 (line in Coconut source)
    "ReadS",  #663 (line in Coconut source)
    "lexDigits",  #664 (line in Coconut source)
    "readLitChar",  #665 (line in Coconut source)
    "lexLitChar",  #666 (line in Coconut source)
    "lex",  #667 (line in Coconut source)
    "readsPrec",  #668 (line in Coconut source)
    "reads",  #669 (line in Coconut source)
    "readParen",  #670 (line in Coconut source)
    "readList",  #671 (line in Coconut source)
    "read"]  #672 (line in Coconut source)
