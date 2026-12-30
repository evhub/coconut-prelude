#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8605680c

# Compiled with Coconut version 3.4.0-post_dev113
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
    _coconut_header_info = ('3.4.0-post_dev113', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
        if _coconut.bool():  #125 (line in Coconut source)
            _coconut_case_esc_5 = _coconut_sentinel  #122 (line in Coconut source)
            return [(_ascii_codes[name], _coconut_case_esc_5[len(name):])  #125 (line in Coconut source)
                for name in _ascii_by_length  #126 (line in Coconut source)
                if _coconut_case_esc_5.startswith(name)  #127 (line in Coconut source)
                ][  #128 (line in Coconut source)
                :1]  #129 (line in Coconut source)
        return [(s[0], s[1:]),]  #131 (line in Coconut source)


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
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0]  #122 (line in Coconut source)
                    .startswith("\\")):  #127 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0][1:]  #122 (line in Coconut source)
                    _coconut_match_set_name_esc = _coconut_match_temp_9  #122 (line in Coconut source)
                    if not _coconut_match_kwargs:  #122 (line in Coconut source)
                        _coconut_match_check_2 = True  #122 (line in Coconut source)
            if _coconut_match_check_2:  #122 (line in Coconut source)
                esc = _coconut_match_set_name_esc  #122 (line in Coconut source)

                return [(_ascii_codes[name], esc[len(name):])  #125 (line in Coconut source)
                    for name in _ascii_by_length  #126 (line in Coconut source)
                    if esc.startswith(name)  #127 (line in Coconut source)
                    ][  #128 (line in Coconut source)
                    :1]  #129 (line in Coconut source)

        if not _coconut_match_check_2:  #131 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #131 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #131 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_10  #131 (line in Coconut source)
                if not _coconut_match_kwargs:  #131 (line in Coconut source)
                    _coconut_match_check_2 = True  #131 (line in Coconut source)
            if _coconut_match_check_2:  #131 (line in Coconut source)
                s = _coconut_match_set_name_s  #131 (line in Coconut source)

                return [(s[0], s[1:]),]  #131 (line in Coconut source)



        if _coconut_match_check_2 is False:  #104 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def readLitChar', _coconut_match_args, _coconut_match_kwargs)  #104 (line in Coconut source)




def lexLitChar(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #134 (line in Coconut source)
    """
    import Data.Char
    lexLitChar :: ReadS String
    -- like readLitChar, but returns the unprocessed text of the character
    """  #139 (line in Coconut source)
    return [(s[:len(s) - len(rest)], rest) for _, rest in readLitChar(s)]  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lexLitChar)  #134 (line in Coconut source)


if TYPE_CHECKING:  #143 (line in Coconut source)
    @_coconut_tco  #143 (line in Coconut source)
    def _read_string_body(acc: T.Tuple[str, ...], rest: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #143 (line in Coconut source)
        """Read the rest of a string literal after its opening quote, after the characters in acc."""  #143 (line in Coconut source)

        if rest == "":  #146 (line in Coconut source)
            return []  #146 (line in Coconut source)
        _coconut_case_item_7 = rest  #147 (line in Coconut source)
        if _coconut.bool():  #147 (line in Coconut source)
            _coconut_case_rest_0 = _coconut_sentinel  #147 (line in Coconut source)
            return [("".join(acc), _coconut_case_rest_0),]  #147 (line in Coconut source)
        _coconut_case_item_8 = rest  #148 (line in Coconut source)
        if _coconut.bool():  #148 (line in Coconut source)
            _coconut_case_rest_1 = _coconut_sentinel  #148 (line in Coconut source)
            return _read_string_body(acc, _coconut_case_rest_1)  #148 (line in Coconut source)
        # a string gap: backslash, whitespace, backslash
        _coconut_case_item_9 = rest  #150 (line in Coconut source)
        if _coconut.bool():  #150 (line in Coconut source)
            gap = _coconut_sentinel  #150 (line in Coconut source)
            if gap[:1].isspace():  #150 (line in Coconut source)
                gap_end = gap.find("\\")  #151 (line in Coconut source)
                return _read_string_body(acc, gap[gap_end + 1:]) if gap_end >= 0 else []  #152 (line in Coconut source)
        if readLitChar(rest):  #153 (line in Coconut source)
            [(c, after)] = readLitChar(rest)  #154 (line in Coconut source)
            return _read_string_body(acc + (c,), after)  #155 (line in Coconut source)
        return []  #156 (line in Coconut source)


#: the digits of each base that a number literal can be written in
else:  #143 (line in Coconut source)
    @_coconut_tco  #143 (line in Coconut source)
    @_coconut_match_params('0 acc, rest', {"acc": 'T.Tuple[str, ...]', "rest": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'})  #143 (line in Coconut source)
    def _read_string_body(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #143 (line in Coconut source)
        """Read the rest of a string literal after its opening quote, after the characters in acc."""  #143 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #143 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #143 (line in Coconut source)
        while True:  #143 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #143 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #143 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #143 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #143 (line in Coconut source)
            if not _coconut_match_check_3:  #146 (line in Coconut source)
                if _coconut_match_args_len == 2:  #146 (line in Coconut source)
                    if _coconut_match_args[1] == "":  #146 (line in Coconut source)
                        if not _coconut_match_kwargs:  #146 (line in Coconut source)
                            _coconut_match_check_3 = True  #146 (line in Coconut source)
                if _coconut_match_check_3:  #146 (line in Coconut source)

                    return []  #146 (line in Coconut source)

            if not _coconut_match_check_3:  #147 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs):  #147 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith('"')):  #147 (line in Coconut source)
                        _coconut_match_set_name_acc = _coconut_match_args[0]  #147 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_args[1][1:]  #147 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_11  #147 (line in Coconut source)
                        if not _coconut_match_kwargs:  #147 (line in Coconut source)
                            _coconut_match_check_3 = True  #147 (line in Coconut source)
                if _coconut_match_check_3:  #147 (line in Coconut source)
                    acc = _coconut_match_set_name_acc  #147 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #147 (line in Coconut source)

                    return [("".join(acc), rest),]  #147 (line in Coconut source)

            if not _coconut_match_check_3:  #148 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs):  #148 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 2) and (_coconut_match_args[1].startswith("\\&")):  #148 (line in Coconut source)
                        _coconut_match_set_name_acc = _coconut_match_args[0]  #148 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_args[1][2:]  #148 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_12  #148 (line in Coconut source)
                        if not _coconut_match_kwargs:  #148 (line in Coconut source)
                            _coconut_match_check_3 = True  #148 (line in Coconut source)
                if _coconut_match_check_3:  #148 (line in Coconut source)
                    acc = _coconut_match_set_name_acc  #148 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #148 (line in Coconut source)

                    try:  #148 (line in Coconut source)
                        _coconut_tre_check_0 = _read_string_body is _coconut_recursive_func_0  #148 (line in Coconut source)
                    except _coconut.NameError:  #148 (line in Coconut source)
                        _coconut_tre_check_0 = False  #148 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #148 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(acc, rest)  #148 (line in Coconut source)
                        continue  #148 (line in Coconut source)
                    else:  #148 (line in Coconut source)
                        return _coconut_tail_call_of(_read_string_body)(acc, rest)  #148 (line in Coconut source)



            if not _coconut_match_check_3:  #150 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs):  #150 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith("\\")):  #150 (line in Coconut source)
                        _coconut_match_set_name_acc = _coconut_match_args[0]  #150 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_args[1][1:]  #150 (line in Coconut source)
                        _coconut_match_set_name_gap = _coconut_match_temp_13  #150 (line in Coconut source)
                        if not _coconut_match_kwargs:  #150 (line in Coconut source)
                            _coconut_match_check_3 = True  #150 (line in Coconut source)
                if _coconut_match_check_3:  #150 (line in Coconut source)
                    acc = _coconut_match_set_name_acc  #150 (line in Coconut source)
                    gap = _coconut_match_set_name_gap  #150 (line in Coconut source)
                    if gap[:1].isspace():  #150 (line in Coconut source)

                        gap_end = gap.find("\\")  #151 (line in Coconut source)
                        if gap_end >= 0:  #152 (line in Coconut source)
                            try:  #152 (line in Coconut source)
                                _coconut_tre_check_0 = _read_string_body is _coconut_recursive_func_0  #152 (line in Coconut source)
                            except _coconut.NameError:  #152 (line in Coconut source)
                                _coconut_tre_check_0 = False  #152 (line in Coconut source)
                            if not TYPE_CHECKING and _coconut_tre_check_0:  #152 (line in Coconut source)
                                (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(acc, gap[gap_end + 1:])  #152 (line in Coconut source)
                                continue  #152 (line in Coconut source)
                            else:  #152 (line in Coconut source)
                                return _coconut_tail_call_of(_read_string_body)(acc, gap[gap_end + 1:])  #152 (line in Coconut source)
                        return []  #152 (line in Coconut source)
                    else:  #150 (line in Coconut source)
                        _coconut_match_check_3 = False  #150 (line in Coconut source)

            if not _coconut_match_check_3:  #153 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #153 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("rest" in _coconut_match_kwargs)):  #153 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("acc")  #153 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rest")  #153 (line in Coconut source)
                    _coconut_match_set_name_acc = _coconut_match_temp_14  #153 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_15  #153 (line in Coconut source)
                    if not _coconut_match_kwargs:  #153 (line in Coconut source)
                        _coconut_match_check_3 = True  #153 (line in Coconut source)
                if _coconut_match_check_3:  #153 (line in Coconut source)
                    acc = _coconut_match_set_name_acc  #153 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #153 (line in Coconut source)
                    if readLitChar(rest):  #153 (line in Coconut source)

                        [(c, after)] = readLitChar(rest)  #154 (line in Coconut source)
                        try:  #155 (line in Coconut source)
                            _coconut_tre_check_0 = _read_string_body is _coconut_recursive_func_0  #155 (line in Coconut source)
                        except _coconut.NameError:  #155 (line in Coconut source)
                            _coconut_tre_check_0 = False  #155 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #155 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(acc + (c,), after)  #155 (line in Coconut source)
                            continue  #155 (line in Coconut source)
                        else:  #155 (line in Coconut source)
                            return _coconut_tail_call_of(_read_string_body)(acc + (c,), after)  #155 (line in Coconut source)

                    else:  #153 (line in Coconut source)
                        _coconut_match_check_3 = False  #153 (line in Coconut source)

            if not _coconut_match_check_3:  #156 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #156 (line in Coconut source)
                if _coconut_match_args_len == 2:  #156 (line in Coconut source)
                    if not _coconut_match_kwargs:  #156 (line in Coconut source)
                        _coconut_match_check_3 = True  #156 (line in Coconut source)
                if _coconut_match_check_3:  #156 (line in Coconut source)

                    return []  #156 (line in Coconut source)




            if _coconut_match_check_3 is False:  #143 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _read_string_body', _coconut_match_args, _coconut_match_kwargs)  #143 (line in Coconut source)
            return None  #143 (line in Coconut source)

    _coconut_recursive_func_0 = _read_string_body  #143 (line in Coconut source)



_base_digits: T.Dict[str, str] = {  #160 (line in Coconut source)
    "x": "0123456789abcdefABCDEF", "o": "01234567", "b": "01"}  #161 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #160 (line in Coconut source)


if TYPE_CHECKING:  #165 (line in Coconut source)
    @_coconut_tco  #165 (line in Coconut source)
    def lex(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #165 (line in Coconut source)
        """
    lex :: ReadS String
    -- lex reads a single Haskell token from the beginning of a string,
    --  skipping leading whitespace, as in the Haskell Report
    """  #165 (line in Coconut source)

        if s[:1].isspace():  #172 (line in Coconut source)
            return lex(s.lstrip())  #172 (line in Coconut source)
        if s == "":  #173 (line in Coconut source)
            return [("", ""),]  #173 (line in Coconut source)
        _coconut_case_item_10 = s  #174 (line in Coconut source)
        if _coconut.bool():  #175 (line in Coconut source)
            _coconut_case_rest_2 = _coconut_sentinel  #174 (line in Coconut source)
            return [("'" + ch + "'", t[1:])  #175 (line in Coconut source)
                for ch, t in lexLitChar(_coconut_case_rest_2)  #176 (line in Coconut source)
                if ch != "'" and t[:1] == "'"]  #177 (line in Coconut source)
        _coconut_case_item_11 = s  #179 (line in Coconut source)
        if _coconut.bool():  #180 (line in Coconut source)
            _coconut_case_rest_3 = _coconut_sentinel  #179 (line in Coconut source)
            return [('"' + _coconut_case_rest_3[:len(_coconut_case_rest_3) - len(t)], t) for _, t in _read_string_body((), _coconut_case_rest_3)]  #180 (line in Coconut source)
        if s[0] in _single_chars:  #182 (line in Coconut source)
            return [(s[0], s[1:]),]  #182 (line in Coconut source)
        _coconut_case_s_0 = _coconut_sentinel  #183 (line in Coconut source)
        if _coconut_case_s_0[0] in _symbol_chars:  #183 (line in Coconut source)
            return [_span(lambda x: x in _symbol_chars, _coconut_case_s_0),]  #183 (line in Coconut source)
        _coconut_case_s_1 = _coconut_sentinel  #184 (line in Coconut source)
        if _coconut_case_s_1[0].isalpha():  #184 (line in Coconut source)
            return [_span(_is_id_char, _coconut_case_s_1),]  #184 (line in Coconut source)
        _coconut_case_item_12 = s  #185 (line in Coconut source)
        if _coconut.bool():  #187 (line in Coconut source)
            based = _coconut_sentinel  #185 (line in Coconut source)
            if based[:1].lower() in _base_digits and based[1:2] and based[1] in _base_digits[based[0].lower()]:  #187 (line in Coconut source)
                _coconut_where_ds_2, _coconut_where_rest_2 = _span(lambda x: x in _base_digits[based[0].lower()], based[1:])  #192 (line in Coconut source)
                return [("0" + based[0] + _coconut_where_ds_2, _coconut_where_rest_2),]  #191 (line in Coconut source)

        _coconut_case_s_2 = _coconut_sentinel  #193 (line in Coconut source)
        if _coconut_case_s_2[0].isdigit():  #193 (line in Coconut source)
            _coconut_where_ds_3, _coconut_where_t_0 = _span(((lambda _coconut_obj: _coconut_obj.isdigit()) if TYPE_CHECKING else _coconut.operator.methodcaller("isdigit")), _coconut_case_s_2)  #195 (line in Coconut source)
            return [(_coconut_where_ds_3 + fe, u) for fe, u in _lex_frac_exp(_coconut_where_t_0)]  #194 (line in Coconut source)

        return []  #196 (line in Coconut source)


# Parsing:


else:  #165 (line in Coconut source)
    @_coconut_tco  #165 (line in Coconut source)
    @_coconut_match_params('0 s', {"s": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'})  #165 (line in Coconut source)
    def lex(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #165 (line in Coconut source)
        """
    lex :: ReadS String
    -- lex reads a single Haskell token from the beginning of a string,
    --  skipping leading whitespace, as in the Haskell Report
    """  #165 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #165 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #165 (line in Coconut source)
        while True:  #165 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #165 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #165 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #165 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #165 (line in Coconut source)
            if not _coconut_match_check_4:  #172 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #172 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #172 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #172 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_16  #172 (line in Coconut source)
                    if not _coconut_match_kwargs:  #172 (line in Coconut source)
                        _coconut_match_check_4 = True  #172 (line in Coconut source)
                if _coconut_match_check_4:  #172 (line in Coconut source)
                    s = _coconut_match_set_name_s  #172 (line in Coconut source)
                    if s[:1].isspace():  #172 (line in Coconut source)

                        try:  #172 (line in Coconut source)
                            _coconut_tre_check_0 = lex is _coconut_recursive_func_1  #172 (line in Coconut source)
                        except _coconut.NameError:  #172 (line in Coconut source)
                            _coconut_tre_check_0 = False  #172 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #172 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(s.lstrip())  #172 (line in Coconut source)
                            continue  #172 (line in Coconut source)
                        else:  #172 (line in Coconut source)
                            return _coconut_tail_call_of(lex)(s.lstrip())  #172 (line in Coconut source)

                    else:  #172 (line in Coconut source)
                        _coconut_match_check_4 = False  #172 (line in Coconut source)

            if not _coconut_match_check_4:  #173 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #173 (line in Coconut source)
                if _coconut_match_args_len == 1:  #173 (line in Coconut source)
                    if _coconut_match_args[0] == "":  #173 (line in Coconut source)
                        if not _coconut_match_kwargs:  #173 (line in Coconut source)
                            _coconut_match_check_4 = True  #173 (line in Coconut source)
                if _coconut_match_check_4:  #173 (line in Coconut source)

                    return [("", ""),]  #173 (line in Coconut source)

            if not _coconut_match_check_4:  #174 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #174 (line in Coconut source)
                if _coconut_match_args_len == 1:  #174 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("'")):  #174 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_args[0][1:]  #174 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_17  #174 (line in Coconut source)
                        if not _coconut_match_kwargs:  #174 (line in Coconut source)
                            _coconut_match_check_4 = True  #174 (line in Coconut source)
                if _coconut_match_check_4:  #174 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #174 (line in Coconut source)

                    return [("'" + ch + "'", t[1:])  #175 (line in Coconut source)
                        for ch, t in lexLitChar(rest)  #176 (line in Coconut source)
                        if ch != "'" and t[:1] == "'"]  #177 (line in Coconut source)

            if not _coconut_match_check_4:  #179 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #179 (line in Coconut source)
                if _coconut_match_args_len == 1:  #179 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith('"')):  #179 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_args[0][1:]  #179 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_18  #179 (line in Coconut source)
                        if not _coconut_match_kwargs:  #179 (line in Coconut source)
                            _coconut_match_check_4 = True  #179 (line in Coconut source)
                if _coconut_match_check_4:  #179 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #179 (line in Coconut source)

                    return [('"' + rest[:len(rest) - len(t)], t) for _, t in _read_string_body((), rest)]  #180 (line in Coconut source)

            if not _coconut_match_check_4:  #182 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #182 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #182 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #182 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_19  #182 (line in Coconut source)
                    if not _coconut_match_kwargs:  #182 (line in Coconut source)
                        _coconut_match_check_4 = True  #182 (line in Coconut source)
                if _coconut_match_check_4:  #182 (line in Coconut source)
                    s = _coconut_match_set_name_s  #182 (line in Coconut source)
                    if s[0] in _single_chars:  #182 (line in Coconut source)

                        return [(s[0], s[1:]),]  #182 (line in Coconut source)
                    else:  #182 (line in Coconut source)
                        _coconut_match_check_4 = False  #182 (line in Coconut source)

            if not _coconut_match_check_4:  #183 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #183 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #183 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #183 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_20  #183 (line in Coconut source)
                    if not _coconut_match_kwargs:  #183 (line in Coconut source)
                        _coconut_match_check_4 = True  #183 (line in Coconut source)
                if _coconut_match_check_4:  #183 (line in Coconut source)
                    s = _coconut_match_set_name_s  #183 (line in Coconut source)
                    if s[0] in _symbol_chars:  #183 (line in Coconut source)

                        return [_span(lambda x: x in _symbol_chars, s),]  #183 (line in Coconut source)
                    else:  #183 (line in Coconut source)
                        _coconut_match_check_4 = False  #183 (line in Coconut source)

            if not _coconut_match_check_4:  #184 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #184 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #184 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #184 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_21  #184 (line in Coconut source)
                    if not _coconut_match_kwargs:  #184 (line in Coconut source)
                        _coconut_match_check_4 = True  #184 (line in Coconut source)
                if _coconut_match_check_4:  #184 (line in Coconut source)
                    s = _coconut_match_set_name_s  #184 (line in Coconut source)
                    if s[0].isalpha():  #184 (line in Coconut source)

                        return [_span(_is_id_char, s),]  #184 (line in Coconut source)
                    else:  #184 (line in Coconut source)
                        _coconut_match_check_4 = False  #184 (line in Coconut source)

            if not _coconut_match_check_4:  #185 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #185 (line in Coconut source)
                if _coconut_match_args_len == 1:  #185 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("0")):  #185 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_args[0][1:]  #185 (line in Coconut source)
                        _coconut_match_set_name_based = _coconut_match_temp_22  #185 (line in Coconut source)
                        if not _coconut_match_kwargs:  #185 (line in Coconut source)
                            _coconut_match_check_4 = True  #185 (line in Coconut source)
                if _coconut_match_check_4:  #185 (line in Coconut source)
                    based = _coconut_match_set_name_based  #185 (line in Coconut source)
                    if based[:1].lower() in _base_digits and based[1:2] and based[1] in _base_digits[based[0].lower()]:  #187 (line in Coconut source)

                        _coconut_where_ds_2, _coconut_where_rest_2 = _span(lambda x: x in _base_digits[based[0].lower()], based[1:])  #192 (line in Coconut source)
                        return [("0" + based[0] + _coconut_where_ds_2, _coconut_where_rest_2),]  #191 (line in Coconut source)

                    else:  #187 (line in Coconut source)
                        _coconut_match_check_4 = False  #185 (line in Coconut source)

            if not _coconut_match_check_4:  #193 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #193 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #193 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #193 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_23  #193 (line in Coconut source)
                    if not _coconut_match_kwargs:  #193 (line in Coconut source)
                        _coconut_match_check_4 = True  #193 (line in Coconut source)
                if _coconut_match_check_4:  #193 (line in Coconut source)
                    s = _coconut_match_set_name_s  #193 (line in Coconut source)
                    if s[0].isdigit():  #193 (line in Coconut source)

                        _coconut_where_ds_3, _coconut_where_t_0 = _span(((lambda _coconut_obj: _coconut_obj.isdigit()) if TYPE_CHECKING else _coconut.operator.methodcaller("isdigit")), s)  #195 (line in Coconut source)
                        return [(_coconut_where_ds_3 + fe, u) for fe, u in _lex_frac_exp(_coconut_where_t_0)]  #194 (line in Coconut source)

                    else:  #193 (line in Coconut source)
                        _coconut_match_check_4 = False  #193 (line in Coconut source)

            if not _coconut_match_check_4:  #196 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #196 (line in Coconut source)
                if _coconut_match_args_len == 1:  #196 (line in Coconut source)
                    if not _coconut_match_kwargs:  #196 (line in Coconut source)
                        _coconut_match_check_4 = True  #196 (line in Coconut source)
                if _coconut_match_check_4:  #196 (line in Coconut source)

                    return []  #196 (line in Coconut source)






            if _coconut_match_check_4 is False:  #165 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def lex', _coconut_match_args, _coconut_match_kwargs)  #165 (line in Coconut source)
            return None  #165 (line in Coconut source)

    _coconut_recursive_func_1 = lex  #165 (line in Coconut source)



def _expect(token: str, s: str) -> _coconut.typing.Optional[str]:  #202 (line in Coconut source)
    """The rest of s after token, if token comes next."""  #203 (line in Coconut source)
    _coconut_match_to_0 = lex(s)  #204 (line in Coconut source)
    _coconut_match_check_5 = False  #204 (line in Coconut source)
    if TYPE_CHECKING:  #204 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_match_to_0,)))  #204 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #204 (line in Coconut source)
        rest = _coconut_sentinel  #204 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_to_0) == 1):  #204 (line in Coconut source)
        _coconut_match_temp_24 = _coconut_match_to_0[0]  #204 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_24) == 2) and (_coconut_match_temp_24[0] == token):  #204 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_24[1]  #204 (line in Coconut source)
            _coconut_match_check_5 = True  #204 (line in Coconut source)
    if _coconut_match_check_5:  #204 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #204 (line in Coconut source)
    if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)):  #204 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'match [(==token, rest)] in lex(s):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #204 (line in Coconut source)
    if _coconut_match_check_5:  #204 (line in Coconut source)
        return rest  #205 (line in Coconut source)
    return None  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expect)  #202 (line in Coconut source)


def _after(tokens: _coconut.typing.Iterable[str], s: str) -> _coconut.typing.Sequence[str]:  #209 (line in Coconut source)
    """The rest of s after tokens, if they come next (as a list of zero or one strs)."""  #210 (line in Coconut source)
    return reduce(  #211 (line in Coconut source)
        lambda rests, token: [  #212 (line in Coconut source)
            u for t in rests for u in (_expect(token, t),) if u is not None],  #213 (line in Coconut source)
        tokens,  #215 (line in Coconut source)
        [s,])  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after)  #209 (line in Coconut source)


if TYPE_CHECKING:  #220 (line in Coconut source)
    def _read_number_token(token: str) -> T.Any:  #220 (line in Coconut source)

        if token[:2].lower() in ("0x", "0o", "0b"):  #222 (line in Coconut source)
            return int(token, 0)  #222 (line in Coconut source)
        if any((c in token for c in ".eE")):  #223 (line in Coconut source)
            return float(token)  #223 (line in Coconut source)
        return int(token)  #224 (line in Coconut source)


# A "fromList [...]" is read before its type is known, which can be one that
# keeps the order of the list, or its duplicates.


else:  #220 (line in Coconut source)
    @_coconut_match_params('0 token', {"token": 'str', "return": 'T.Any'})  #220 (line in Coconut source)
    def _read_number_token(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #220 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #220 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #220 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #220 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #220 (line in Coconut source)
        if not _coconut_match_check_6:  #222 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #222 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("token" in _coconut_match_kwargs)):  #222 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("token")  #222 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_25  #222 (line in Coconut source)
                if not _coconut_match_kwargs:  #222 (line in Coconut source)
                    _coconut_match_check_6 = True  #222 (line in Coconut source)
            if _coconut_match_check_6:  #222 (line in Coconut source)
                token = _coconut_match_set_name_token  #222 (line in Coconut source)
                if token[:2].lower() in ("0x", "0o", "0b"):  #222 (line in Coconut source)

                    return int(token, 0)  #222 (line in Coconut source)
                else:  #222 (line in Coconut source)
                    _coconut_match_check_6 = False  #222 (line in Coconut source)

        if not _coconut_match_check_6:  #223 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #223 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("token" in _coconut_match_kwargs)):  #223 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("token")  #223 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_26  #223 (line in Coconut source)
                if not _coconut_match_kwargs:  #223 (line in Coconut source)
                    _coconut_match_check_6 = True  #223 (line in Coconut source)
            if _coconut_match_check_6:  #223 (line in Coconut source)
                token = _coconut_match_set_name_token  #223 (line in Coconut source)
                if any((c in token for c in ".eE")):  #223 (line in Coconut source)

                    return float(token)  #223 (line in Coconut source)
                else:  #223 (line in Coconut source)
                    _coconut_match_check_6 = False  #223 (line in Coconut source)

        if not _coconut_match_check_6:  #224 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #224 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("token" in _coconut_match_kwargs)):  #224 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("token")  #224 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_27  #224 (line in Coconut source)
                if not _coconut_match_kwargs:  #224 (line in Coconut source)
                    _coconut_match_check_6 = True  #224 (line in Coconut source)
            if _coconut_match_check_6:  #224 (line in Coconut source)
                token = _coconut_match_set_name_token  #224 (line in Coconut source)

                return int(token)  #224 (line in Coconut source)







        if _coconut_match_check_6 is False:  #220 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_number_token', _coconut_match_args, _coconut_match_kwargs)  #220 (line in Coconut source)




class _ListedDict(dict):  #231 (line in Coconut source)
    listed: T.List[T.Any]  #232 (line in Coconut source)


    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #232 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #232 (line in Coconut source)

class _ListedSet(set):  #235 (line in Coconut source)
    listed: T.List[T.Any]  #236 (line in Coconut source)


    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #236 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #236 (line in Coconut source)

def _from_list(items: T.List[T.Any]) -> T.Any:  #239 (line in Coconut source)
    """The dict or set of what's in a list, which keeps the list."""  #240 (line in Coconut source)
    pairs = all(((isinstance)(x, tuple) and len(x) == 2 for x in items))  #241 (line in Coconut source)
    found = (  #242 (line in Coconut source)
        _ListedDict(items)  #243 (line in Coconut source)
        if pairs  #244 (line in Coconut source)
        else _ListedSet((tuple(x) if (isinstance)(x, list) else x for x in items)))  #245 (line in Coconut source)
    found.listed = items  # NOQA (setting the field of a new object)  #247 (line in Coconut source)
    return found  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_list)  #239 (line in Coconut source)


if TYPE_CHECKING:  #251 (line in Coconut source)
    @_coconut_tco  #251 (line in Coconut source)
    def _plain(x: T.Any) -> T.Any:  #251 (line in Coconut source)
        """What was read, with ordinary dicts and sets."""  #251 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(_ListedDict, _coconut.typing.cast(_ListedDict, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #254 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #254 (line in Coconut source)
            _coconut_case_x_0 = x  #254 (line in Coconut source)
            return {_plain(k): _plain(v) for k, v in _coconut_case_x_0.items()}  #254 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(_ListedSet, _coconut.typing.cast(_ListedSet, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #255 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #255 (line in Coconut source)
            _coconut_case_x_1 = x  #255 (line in Coconut source)
            return set(map(_plain, _coconut_case_x_1))  #255 (line in Coconut source)
        if _coconut.isinstance(x, list):  #256 (line in Coconut source)
            _coconut_case_x_2 = x  #256 (line in Coconut source)
            return [_plain(y) for y in _coconut_case_x_2]  #256 (line in Coconut source)
        _coconut_case_x_3 = x  #257 (line in Coconut source)
        if type(_coconut_case_x_3) is tuple:  #257 (line in Coconut source)
            return tuple(map(_plain, _coconut_case_x_3))  #257 (line in Coconut source)
        _coconut_case_item_13 = x  #258 (line in Coconut source)
        if _coconut.bool():  #259 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #258 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, tuple)  #259 (line in Coconut source)
            if (hasattr)(_coconut_case_x_4, "_fields"):  #259 (line in Coconut source)
                return type(_coconut_case_x_4)(*map(_plain, tuple.__iter__(_coconut_case_x_4)))  #260 (line in Coconut source)
        _coconut_case_x_5 = _coconut_sentinel  #261 (line in Coconut source)
        return _coconut_case_x_5  #261 (line in Coconut source)


else:  #251 (line in Coconut source)
    @_coconut_tco  #251 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.Any'})  #251 (line in Coconut source)
    def _plain(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #251 (line in Coconut source)
        """What was read, with ordinary dicts and sets."""  #251 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #251 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #251 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #251 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #251 (line in Coconut source)
        if not _coconut_match_check_7:  #254 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #254 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #254 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #254 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_28, _ListedDict):  #254 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_28  #254 (line in Coconut source)
                    if not _coconut_match_kwargs:  #254 (line in Coconut source)
                        _coconut_match_check_7 = True  #254 (line in Coconut source)
            if _coconut_match_check_7:  #254 (line in Coconut source)
                x = _coconut_match_set_name_x  #254 (line in Coconut source)

                return {_plain(k): _plain(v) for k, v in x.items()}  #254 (line in Coconut source)

        if not _coconut_match_check_7:  #255 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #255 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #255 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #255 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_29, _ListedSet):  #255 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_29  #255 (line in Coconut source)
                    if not _coconut_match_kwargs:  #255 (line in Coconut source)
                        _coconut_match_check_7 = True  #255 (line in Coconut source)
            if _coconut_match_check_7:  #255 (line in Coconut source)
                x = _coconut_match_set_name_x  #255 (line in Coconut source)

                return set(map(_plain, x))  #255 (line in Coconut source)

        if not _coconut_match_check_7:  #256 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #256 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #256 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #256 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_30, list):  #256 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_30  #256 (line in Coconut source)
                    if not _coconut_match_kwargs:  #256 (line in Coconut source)
                        _coconut_match_check_7 = True  #256 (line in Coconut source)
            if _coconut_match_check_7:  #256 (line in Coconut source)
                x = _coconut_match_set_name_x  #256 (line in Coconut source)

                return [_plain(y) for y in x]  #256 (line in Coconut source)

        if not _coconut_match_check_7:  #257 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #257 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #257 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #257 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_31  #257 (line in Coconut source)
                if not _coconut_match_kwargs:  #257 (line in Coconut source)
                    _coconut_match_check_7 = True  #257 (line in Coconut source)
            if _coconut_match_check_7:  #257 (line in Coconut source)
                x = _coconut_match_set_name_x  #257 (line in Coconut source)
                if type(x) is tuple:  #257 (line in Coconut source)

                    return tuple(map(_plain, x))  #257 (line in Coconut source)
                else:  #257 (line in Coconut source)
                    _coconut_match_check_7 = False  #257 (line in Coconut source)

        if not _coconut_match_check_7:  #258 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #258 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #258 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #258 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_32, tuple):  #258 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_32  #258 (line in Coconut source)
                    if not _coconut_match_kwargs:  #258 (line in Coconut source)
                        _coconut_match_check_7 = True  #258 (line in Coconut source)
            if _coconut_match_check_7:  #258 (line in Coconut source)
                x = _coconut_match_set_name_x  #258 (line in Coconut source)
                if (hasattr)(x, "_fields"):  #259 (line in Coconut source)

                    return _coconut_tail_call_of(type(x))(*map(_plain, tuple.__iter__(x)))  #260 (line in Coconut source)
                else:  #259 (line in Coconut source)
                    _coconut_match_check_7 = False  #258 (line in Coconut source)

        if not _coconut_match_check_7:  #261 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #261 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #261 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #261 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_33  #261 (line in Coconut source)
                if not _coconut_match_kwargs:  #261 (line in Coconut source)
                    _coconut_match_check_7 = True  #261 (line in Coconut source)
            if _coconut_match_check_7:  #261 (line in Coconut source)
                x = _coconut_match_set_name_x  #261 (line in Coconut source)

                return x  #261 (line in Coconut source)



        if _coconut_match_check_7 is False:  #251 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _plain', _coconut_match_args, _coconut_match_kwargs)  #251 (line in Coconut source)




if TYPE_CHECKING:  #264 (line in Coconut source)
    @_coconut_tco  #264 (line in Coconut source)
    def _read_items(close: str, states: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], str])], done: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]:  #264 (line in Coconut source)
        """
    Read the rest of comma-separated sequences up to close: states holds the
    partial parses (items so far, rest of the input), and done the complete
    ones. Tail-recursive, so long lists don't overflow the stack.
    """  #264 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((states,)))  #275 (line in Coconut source)
        if _coconut.isinstance(states, _coconut.abc.Sequence) and not _coconut.isinstance(states, (_coconut.str, _coconut.bytes)) and _coconut.len(states) == 0:  #275 (line in Coconut source)
            return done  #275 (line in Coconut source)
        return _read_items(  #276 (line in Coconut source)
            close, [  #277 (line in Coconut source)
                (acc + (x,), u)  #279 (line in Coconut source)
                for acc, t in states  #280 (line in Coconut source)
                for v in _after([",",], t)  #281 (line in Coconut source)
                for x, u in _reads_prec(0, v)],  #282 (line in Coconut source)
            list(done) + [  #284 (line in Coconut source)
                (list(acc), end) for acc, t in states for end in _after([close,], t)])  #285 (line in Coconut source)


else:  #264 (line in Coconut source)
    @_coconut_tco  #264 (line in Coconut source)
    @_coconut_match_params('0 close, states, done', {"close": 'str', "states": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], str])]', "done": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]'})  #264 (line in Coconut source)
    def _read_items(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #264 (line in Coconut source)
        """
    Read the rest of comma-separated sequences up to close: states holds the
    partial parses (items so far, rest of the input), and done the complete
    ones. Tail-recursive, so long lists don't overflow the stack.
    """  #264 (line in Coconut source)
        def _coconut_mock_2(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #264 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #264 (line in Coconut source)
        while True:  #264 (line in Coconut source)

            _coconut_match_check_8 = False  # type: _coconut.bool  #264 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #264 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #264 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #264 (line in Coconut source)
            if not _coconut_match_check_8:  #275 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #275 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #275 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[1]  #275 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #275 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list) or _coconut.isinstance(_coconut_match_temp_34, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_34) == 0):  #275 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_35  #275 (line in Coconut source)
                        if not _coconut_match_kwargs:  #275 (line in Coconut source)
                            _coconut_match_check_8 = True  #275 (line in Coconut source)
                if _coconut_match_check_8:  #275 (line in Coconut source)
                    done = _coconut_match_set_name_done  #275 (line in Coconut source)
                    if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_34, _coconut.str_like_types)):  #275 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [], done)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #275 (line in Coconut source)

                    return done  #275 (line in Coconut source)

            if not _coconut_match_check_8:  #276 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #276 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("close" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("states" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #276 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("close")  #276 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("states")  #276 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #276 (line in Coconut source)
                    _coconut_match_set_name_close = _coconut_match_temp_36  #276 (line in Coconut source)
                    _coconut_match_set_name_states = _coconut_match_temp_37  #276 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_temp_38  #276 (line in Coconut source)
                    if not _coconut_match_kwargs:  #276 (line in Coconut source)
                        _coconut_match_check_8 = True  #276 (line in Coconut source)
                if _coconut_match_check_8:  #276 (line in Coconut source)
                    close = _coconut_match_set_name_close  #276 (line in Coconut source)
                    states = _coconut_match_set_name_states  #276 (line in Coconut source)
                    done = _coconut_match_set_name_done  #276 (line in Coconut source)

                    try:  #276 (line in Coconut source)
                        _coconut_tre_check_0 = _read_items is _coconut_recursive_func_2  #276 (line in Coconut source)
                    except _coconut.NameError:  #276 (line in Coconut source)
                        _coconut_tre_check_0 = False  #276 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #276 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_2(close, [  #276 (line in Coconut source)
                                (acc + (x,), u)  #279 (line in Coconut source)
                                for acc, t in states  #280 (line in Coconut source)
                                for v in _after([",",], t)  #281 (line in Coconut source)
                                for x, u in _reads_prec(0, v)],  #282 (line in Coconut source)
                            list(done) + [  #284 (line in Coconut source)
                                (list(acc), end) for acc, t in states for end in _after([close,], t)])  #285 (line in Coconut source)
                        continue  #276 (line in Coconut source)
                    else:  #276 (line in Coconut source)
                        return _coconut_tail_call_of(_read_items)(  #276 (line in Coconut source)
                            close, [  #277 (line in Coconut source)
                                (acc + (x,), u)  #279 (line in Coconut source)
                                for acc, t in states  #280 (line in Coconut source)
                                for v in _after([",",], t)  #281 (line in Coconut source)
                                for x, u in _reads_prec(0, v)],  #282 (line in Coconut source)
                            list(done) + [  #284 (line in Coconut source)
                                (list(acc), end) for acc, t in states for end in _after([close,], t)])  #285 (line in Coconut source)




            if _coconut_match_check_8 is False:  #264 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _read_items', _coconut_match_args, _coconut_match_kwargs)  #264 (line in Coconut source)
            return None  #264 (line in Coconut source)

    _coconut_recursive_func_2 = _read_items  #264 (line in Coconut source)



@_coconut_tco  #290 (line in Coconut source)
def _read_sequence(close: str, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]:  #290 (line in Coconut source)
    """Read a comma-separated sequence up to close (after the opening bracket)."""  #291 (line in Coconut source)
    if TYPE_CHECKING:  #292 (line in Coconut source)
        return [([], end) for end in _after([close,], s)] or _read_items(  #292 (line in Coconut source)
            close, [((x,), t) for x, t in _reads_prec(0, s)], [])  #293 (line in Coconut source)
    else:  #292 (line in Coconut source)
        _coconut_tail_operand_0 = [([], end) for end in _after([close,], s)]  #292 (line in Coconut source)
        if _coconut_tail_operand_0:  #292 (line in Coconut source)
            return _coconut_tail_operand_0  #292 (line in Coconut source)
        return _coconut_tail_call_of(_read_items)(  #292 (line in Coconut source)
            close, [((x,), t) for x, t in _reads_prec(0, s)], [])  #293 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_sequence)  #290 (line in Coconut source)


if TYPE_CHECKING:  #297 (line in Coconut source)
    def _read_constructor_args(con: T.Any, acc: T.Tuple[T.Any, ...], s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #297 (line in Coconut source)
        """Read the rest of a constructor's arguments (after the ones in acc)."""  #297 (line in Coconut source)

        _coconut_case_con_0 = con  #300 (line in Coconut source)
        if len(acc) == len(_coconut_case_con_0._fields):  #300 (line in Coconut source)
            return [(_coconut_case_con_0(*acc), s),]  #300 (line in Coconut source)
        return [  #301 (line in Coconut source)
            r  #302 (line in Coconut source)
            for x, t in _reads_prec(11, s)  #303 (line in Coconut source)
            for r in _read_constructor_args(con, acc + (x,), t)]  #304 (line in Coconut source)


else:  #297 (line in Coconut source)
    @_coconut_match_params('0 con, acc, s', {"con": 'T.Any', "acc": 'T.Tuple[T.Any, ...]', "s": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #297 (line in Coconut source)
    def _read_constructor_args(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #297 (line in Coconut source)
        """Read the rest of a constructor's arguments (after the ones in acc)."""  #297 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #297 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #297 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #297 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #297 (line in Coconut source)
        if not _coconut_match_check_9:  #300 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #300 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #300 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("con")  #300 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("acc")  #300 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #300 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_39  #300 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_40  #300 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_41  #300 (line in Coconut source)
                if not _coconut_match_kwargs:  #300 (line in Coconut source)
                    _coconut_match_check_9 = True  #300 (line in Coconut source)
            if _coconut_match_check_9:  #300 (line in Coconut source)
                con = _coconut_match_set_name_con  #300 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #300 (line in Coconut source)
                s = _coconut_match_set_name_s  #300 (line in Coconut source)
                if len(acc) == len(con._fields):  #300 (line in Coconut source)

                    return [(con(*acc), s),]  #300 (line in Coconut source)
                else:  #300 (line in Coconut source)
                    _coconut_match_check_9 = False  #300 (line in Coconut source)

        if not _coconut_match_check_9:  #301 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #301 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #301 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("con")  #301 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("acc")  #301 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #301 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_42  #301 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_43  #301 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_44  #301 (line in Coconut source)
                if not _coconut_match_kwargs:  #301 (line in Coconut source)
                    _coconut_match_check_9 = True  #301 (line in Coconut source)
            if _coconut_match_check_9:  #301 (line in Coconut source)
                con = _coconut_match_set_name_con  #301 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #301 (line in Coconut source)
                s = _coconut_match_set_name_s  #301 (line in Coconut source)

                return [r  #302 (line in Coconut source)
                    for x, t in _reads_prec(11, s)  #303 (line in Coconut source)
                    for r in _read_constructor_args(con, acc + (x,), t)]  #304 (line in Coconut source)



        if _coconut_match_check_9 is False:  #297 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_constructor_args', _coconut_match_args, _coconut_match_kwargs)  #297 (line in Coconut source)




if TYPE_CHECKING:  #308 (line in Coconut source)
    def _read_record(con: T.Any, acc: T.Tuple[T.Any, ...], s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #308 (line in Coconut source)
        """Read the rest of the {field = value, ...} part of record syntax (after the fields in acc)."""  #308 (line in Coconut source)

        _coconut_case_con_1 = con  #311 (line in Coconut source)
        if len(acc) == len(_coconut_case_con_1._fields):  #314 (line in Coconut source)
            return [(_coconut_case_con_1(*acc), t) for t in _after(["}",], s)]  #315 (line in Coconut source)
        _coconut_case_con_2 = _coconut_sentinel  #316 (line in Coconut source)
        return [  #316 (line in Coconut source)
            r  #317 (line in Coconut source)
            for t in _after(["," if acc else "{", _coconut_case_con_2._fields[len(acc)], "="], s)  #318 (line in Coconut source)
            for x, u in _reads_prec(0, t)  #319 (line in Coconut source)
            for r in _read_record(_coconut_case_con_2, acc + (x,), u)]  #320 (line in Coconut source)


else:  #308 (line in Coconut source)
    @_coconut_match_params('0 con, acc, s', {"con": 'T.Any', "acc": 'T.Tuple[T.Any, ...]', "s": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #308 (line in Coconut source)
    def _read_record(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #308 (line in Coconut source)
        """Read the rest of the {field = value, ...} part of record syntax (after the fields in acc)."""  #308 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #308 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #308 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #308 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #308 (line in Coconut source)
        if not _coconut_match_check_10:  #311 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #311 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #311 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("con")  #311 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("acc")  #311 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #311 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_45  #311 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_46  #311 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_47  #311 (line in Coconut source)
                if not _coconut_match_kwargs:  #311 (line in Coconut source)
                    _coconut_match_check_10 = True  #311 (line in Coconut source)
            if _coconut_match_check_10:  #311 (line in Coconut source)
                con = _coconut_match_set_name_con  #311 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #311 (line in Coconut source)
                s = _coconut_match_set_name_s  #311 (line in Coconut source)
                if len(acc) == len(con._fields):  #314 (line in Coconut source)

                    return [(con(*acc), t) for t in _after(["}",], s)]  #315 (line in Coconut source)
                else:  #314 (line in Coconut source)
                    _coconut_match_check_10 = False  #311 (line in Coconut source)

        if not _coconut_match_check_10:  #316 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #316 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #316 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("con")  #316 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("acc")  #316 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #316 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_48  #316 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_49  #316 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_50  #316 (line in Coconut source)
                if not _coconut_match_kwargs:  #316 (line in Coconut source)
                    _coconut_match_check_10 = True  #316 (line in Coconut source)
            if _coconut_match_check_10:  #316 (line in Coconut source)
                con = _coconut_match_set_name_con  #316 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #316 (line in Coconut source)
                s = _coconut_match_set_name_s  #316 (line in Coconut source)

                return [r  #317 (line in Coconut source)
                    for t in _after(["," if acc else "{", con._fields[len(acc)], "="], s)  #318 (line in Coconut source)
                    for x, u in _reads_prec(0, t)  #319 (line in Coconut source)
                    for r in _read_record(con, acc + (x,), u)]  #320 (line in Coconut source)



        if _coconut_match_check_10 is False:  #308 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_record', _coconut_match_args, _coconut_match_kwargs)  #308 (line in Coconut source)




if TYPE_CHECKING:  #324 (line in Coconut source)
    @_coconut_tco  #324 (line in Coconut source)
    def _read_constructor(d: int, con: T.Any, rest: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #324 (line in Coconut source)

        _coconut_case_con_3 = con  #326 (line in Coconut source)
        if not _coconut_case_con_3._fields:  #326 (line in Coconut source)
            return [(_coconut_case_con_3(), rest),]  #326 (line in Coconut source)
        _coconut_case_con_4 = con  #327 (line in Coconut source)
        if getattr(_coconut_case_con_4, "__record_syntax__", False) and d <= 11:  #330 (line in Coconut source)
            return _read_record(_coconut_case_con_4, (), rest)  #331 (line in Coconut source)
        _coconut_case_con_5 = _coconut_sentinel  #332 (line in Coconut source)
        if d <= 10:  #332 (line in Coconut source)
            return _read_constructor_args(_coconut_case_con_5, (), rest)  #332 (line in Coconut source)
        return []  #333 (line in Coconut source)


else:  #324 (line in Coconut source)
    @_coconut_tco  #324 (line in Coconut source)
    @_coconut_match_params('0 d, con, rest', {"d": 'int', "con": 'T.Any', "rest": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #324 (line in Coconut source)
    def _read_constructor(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #324 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #324 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #324 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #324 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #324 (line in Coconut source)
        if not _coconut_match_check_11:  #326 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #326 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #326 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("con")  #326 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #326 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_51  #326 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_52  #326 (line in Coconut source)
                if not _coconut_match_kwargs:  #326 (line in Coconut source)
                    _coconut_match_check_11 = True  #326 (line in Coconut source)
            if _coconut_match_check_11:  #326 (line in Coconut source)
                con = _coconut_match_set_name_con  #326 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #326 (line in Coconut source)
                if not con._fields:  #326 (line in Coconut source)

                    return [(con(), rest),]  #326 (line in Coconut source)
                else:  #326 (line in Coconut source)
                    _coconut_match_check_11 = False  #326 (line in Coconut source)

        if not _coconut_match_check_11:  #327 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #327 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #327 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #327 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("con")  #327 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #327 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_53  #327 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_54  #327 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_55  #327 (line in Coconut source)
                if not _coconut_match_kwargs:  #327 (line in Coconut source)
                    _coconut_match_check_11 = True  #327 (line in Coconut source)
            if _coconut_match_check_11:  #327 (line in Coconut source)
                d = _coconut_match_set_name_d  #327 (line in Coconut source)
                con = _coconut_match_set_name_con  #327 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #327 (line in Coconut source)
                if getattr(con, "__record_syntax__", False) and d <= 11:  #330 (line in Coconut source)

                    return _coconut_tail_call_of(_read_record)(con, (), rest)  #331 (line in Coconut source)
                else:  #330 (line in Coconut source)
                    _coconut_match_check_11 = False  #327 (line in Coconut source)

        if not _coconut_match_check_11:  #332 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #332 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #332 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #332 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("con")  #332 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #332 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_56  #332 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_57  #332 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_58  #332 (line in Coconut source)
                if not _coconut_match_kwargs:  #332 (line in Coconut source)
                    _coconut_match_check_11 = True  #332 (line in Coconut source)
            if _coconut_match_check_11:  #332 (line in Coconut source)
                d = _coconut_match_set_name_d  #332 (line in Coconut source)
                con = _coconut_match_set_name_con  #332 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #332 (line in Coconut source)
                if d <= 10:  #332 (line in Coconut source)

                    return _coconut_tail_call_of(_read_constructor_args)(con, (), rest)  #332 (line in Coconut source)
                else:  #332 (line in Coconut source)
                    _coconut_match_check_11 = False  #332 (line in Coconut source)

        if not _coconut_match_check_11:  #333 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #333 (line in Coconut source)
            if _coconut_match_args_len == 3:  #333 (line in Coconut source)
                if not _coconut_match_kwargs:  #333 (line in Coconut source)
                    _coconut_match_check_11 = True  #333 (line in Coconut source)
            if _coconut_match_check_11:  #333 (line in Coconut source)

                return []  #333 (line in Coconut source)



        if _coconut_match_check_11 is False:  #324 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_constructor', _coconut_match_args, _coconut_match_kwargs)  #324 (line in Coconut source)




if TYPE_CHECKING:  #336 (line in Coconut source)
    @_coconut_tco  #336 (line in Coconut source)
    def _read_token(d: int, token: str, rest: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #336 (line in Coconut source)
        """Read the value that starts with token (with rest after it) at precedence d."""  #336 (line in Coconut source)

        if token == "":  #339 (line in Coconut source)
            return []  #339 (line in Coconut source)
        if token == "(":  #340 (line in Coconut source)
            return [(items[0] if len(items) == 1 else tuple(items), t)  #341 (line in Coconut source)
                for items, t in _read_sequence(")", rest)]  #342 (line in Coconut source)
        if token == "[":  #344 (line in Coconut source)
            return _read_sequence("]", rest)  #344 (line in Coconut source)
        if token[0].isdigit():  #345 (line in Coconut source)
            return [(_read_number_token(token), rest),]  #345 (line in Coconut source)
        if token == "-":  #346 (line in Coconut source)
            if d <= 6:  #346 (line in Coconut source)
                return [(-x, t) for x, t in _read_atom(7, rest) if (isinstance)(x, (int, float, _Fraction))]  #347 (line in Coconut source)
        _coconut_case_item_14 = token  #349 (line in Coconut source)
        if _coconut.bool():  #349 (line in Coconut source)
            _coconut_case_body_0 = _coconut_sentinel  #349 (line in Coconut source)
            return [(val, rest) for val, _ in _read_string_body((), _coconut_case_body_0)]  #349 (line in Coconut source)
        _coconut_case_item_15 = token  #350 (line in Coconut source)
        if _coconut.bool():  #350 (line in Coconut source)
            _coconut_case_body_1 = _coconut_sentinel  #350 (line in Coconut source)
            return [(c, rest) for c, _ in readLitChar(_coconut_case_body_1[:-1])]  #350 (line in Coconut source)
        if (token == "True" or token == "False"):  #351 (line in Coconut source)
            _coconut_case_token_0 = token  #351 (line in Coconut source)
            return [(_coconut_case_token_0 == "True", rest),]  #351 (line in Coconut source)
        if token == "fromList":  #352 (line in Coconut source)
            if d <= 10:  #352 (line in Coconut source)
                return [(_from_list(items), t)  #353 (line in Coconut source)
                    for items, t in _reads_prec(11, rest)  #354 (line in Coconut source)
                    if (isinstance)(items, list)]  #355 (line in Coconut source)
        if (token == "NaN" or  #357 (line in Coconut source)
            token == "Infinity"):  #358 (line in Coconut source)
            _coconut_case_token_1 = token  #358 (line in Coconut source)
            return [(float(_coconut_case_token_1.lower().replace("infinity", "inf")), rest),]  #358 (line in Coconut source)
        return next(filter(bool, (  #360 (line in Coconut source)
            [r for con in cons for r in _read_constructor(d, con, rest)]  #361 (line in Coconut source)
            for cons in _constructors_named(token))), [])  #362 (line in Coconut source)


else:  #336 (line in Coconut source)
    @_coconut_tco  #336 (line in Coconut source)
    @_coconut_match_params('0 d, token, rest', {"d": 'int', "token": 'str', "rest": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #336 (line in Coconut source)
    def _read_token(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #336 (line in Coconut source)
        """Read the value that starts with token (with rest after it) at precedence d."""  #336 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #336 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #336 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #336 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #336 (line in Coconut source)
        if not _coconut_match_check_12:  #339 (line in Coconut source)
            if _coconut_match_args_len == 3:  #339 (line in Coconut source)
                if _coconut_match_args[1] == "":  #339 (line in Coconut source)
                    if not _coconut_match_kwargs:  #339 (line in Coconut source)
                        _coconut_match_check_12 = True  #339 (line in Coconut source)
            if _coconut_match_check_12:  #339 (line in Coconut source)

                return []  #339 (line in Coconut source)

        if not _coconut_match_check_12:  #340 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #340 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #340 (line in Coconut source)
                if _coconut_match_args[1] == "(":  #340 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #340 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_59  #340 (line in Coconut source)
                    if not _coconut_match_kwargs:  #340 (line in Coconut source)
                        _coconut_match_check_12 = True  #340 (line in Coconut source)
            if _coconut_match_check_12:  #340 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #340 (line in Coconut source)

                return [(items[0] if len(items) == 1 else tuple(items), t)  #341 (line in Coconut source)
                    for items, t in _read_sequence(")", rest)]  #342 (line in Coconut source)

        if not _coconut_match_check_12:  #344 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #344 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #344 (line in Coconut source)
                if _coconut_match_args[1] == "[":  #344 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #344 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_60  #344 (line in Coconut source)
                    if not _coconut_match_kwargs:  #344 (line in Coconut source)
                        _coconut_match_check_12 = True  #344 (line in Coconut source)
            if _coconut_match_check_12:  #344 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #344 (line in Coconut source)

                return _coconut_tail_call_of(_read_sequence)("]", rest)  #344 (line in Coconut source)

        if not _coconut_match_check_12:  #345 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #345 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("token" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #345 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("token")  #345 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #345 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_61  #345 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_62  #345 (line in Coconut source)
                if not _coconut_match_kwargs:  #345 (line in Coconut source)
                    _coconut_match_check_12 = True  #345 (line in Coconut source)
            if _coconut_match_check_12:  #345 (line in Coconut source)
                token = _coconut_match_set_name_token  #345 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #345 (line in Coconut source)
                if token[0].isdigit():  #345 (line in Coconut source)

                    return [(_read_number_token(token), rest),]  #345 (line in Coconut source)
                else:  #345 (line in Coconut source)
                    _coconut_match_check_12 = False  #345 (line in Coconut source)

        if not _coconut_match_check_12:  #346 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #346 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("d" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #346 (line in Coconut source)
                if _coconut_match_args[1] == "-":  #346 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #346 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #346 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_63  #346 (line in Coconut source)
                    if not _coconut_match_kwargs:  #346 (line in Coconut source)
                        _coconut_match_check_12 = True  #346 (line in Coconut source)
            if _coconut_match_check_12:  #346 (line in Coconut source)
                d = _coconut_match_set_name_d  #346 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #346 (line in Coconut source)
                if d <= 6:  #346 (line in Coconut source)

                    return [(-x, t) for x, t in _read_atom(7, rest) if (isinstance)(x, (int, float, _Fraction))]  #347 (line in Coconut source)
                else:  #346 (line in Coconut source)
                    _coconut_match_check_12 = False  #346 (line in Coconut source)

        if not _coconut_match_check_12:  #349 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #349 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #349 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith('"')):  #349 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #349 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_args[1][1:]  #349 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_64  #349 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_65  #349 (line in Coconut source)
                    if not _coconut_match_kwargs:  #349 (line in Coconut source)
                        _coconut_match_check_12 = True  #349 (line in Coconut source)
            if _coconut_match_check_12:  #349 (line in Coconut source)
                body = _coconut_match_set_name_body  #349 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #349 (line in Coconut source)

                return [(val, rest) for val, _ in _read_string_body((), body)]  #349 (line in Coconut source)

        if not _coconut_match_check_12:  #350 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #350 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #350 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith("'")):  #350 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #350 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_args[1][1:]  #350 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_66  #350 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_67  #350 (line in Coconut source)
                    if not _coconut_match_kwargs:  #350 (line in Coconut source)
                        _coconut_match_check_12 = True  #350 (line in Coconut source)
            if _coconut_match_check_12:  #350 (line in Coconut source)
                body = _coconut_match_set_name_body  #350 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #350 (line in Coconut source)

                return [(c, rest) for c, _ in readLitChar(body[:-1])]  #350 (line in Coconut source)

        if not _coconut_match_check_12:  #351 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #351 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("token" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #351 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("token")  #351 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #351 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_68  #351 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_69  #351 (line in Coconut source)
                if not _coconut_match_kwargs:  #351 (line in Coconut source)
                    _coconut_match_check_12 = True  #351 (line in Coconut source)
            if _coconut_match_check_12:  #351 (line in Coconut source)
                _coconut_match_check_12 = False  #351 (line in Coconut source)
                if not _coconut_match_check_12:  #351 (line in Coconut source)
                    if _coconut_match_temp_68 == "True":  #351 (line in Coconut source)
                        _coconut_match_check_12 = True  #351 (line in Coconut source)

                if not _coconut_match_check_12:  #351 (line in Coconut source)
                    if _coconut_match_temp_68 == "False":  #351 (line in Coconut source)
                        _coconut_match_check_12 = True  #351 (line in Coconut source)

            if _coconut_match_check_12:  #351 (line in Coconut source)
                token = _coconut_match_set_name_token  #351 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #351 (line in Coconut source)

                return [(token == "True", rest),]  #351 (line in Coconut source)

        if not _coconut_match_check_12:  #352 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #352 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("d" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #352 (line in Coconut source)
                if _coconut_match_args[1] == "fromList":  #352 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #352 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #352 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_70  #352 (line in Coconut source)
                    if not _coconut_match_kwargs:  #352 (line in Coconut source)
                        _coconut_match_check_12 = True  #352 (line in Coconut source)
            if _coconut_match_check_12:  #352 (line in Coconut source)
                d = _coconut_match_set_name_d  #352 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #352 (line in Coconut source)
                if d <= 10:  #352 (line in Coconut source)

                    return [(_from_list(items), t)  #353 (line in Coconut source)
                        for items, t in _reads_prec(11, rest)  #354 (line in Coconut source)
                        if (isinstance)(items, list)]  #355 (line in Coconut source)
                else:  #352 (line in Coconut source)
                    _coconut_match_check_12 = False  #352 (line in Coconut source)

        if not _coconut_match_check_12:  #357 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #357 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("token" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #357 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("token")  #357 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #357 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_71  #357 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_72  #357 (line in Coconut source)
                if not _coconut_match_kwargs:  #357 (line in Coconut source)
                    _coconut_match_check_12 = True  #357 (line in Coconut source)
            if _coconut_match_check_12:  #357 (line in Coconut source)
                _coconut_match_check_12 = False  #357 (line in Coconut source)
                if not _coconut_match_check_12:  #357 (line in Coconut source)
                    if _coconut_match_temp_71 == "NaN":  #357 (line in Coconut source)
                        _coconut_match_check_12 = True  #357 (line in Coconut source)

                if not _coconut_match_check_12:  #357 (line in Coconut source)
                    if _coconut_match_temp_71 == "Infinity":  #357 (line in Coconut source)
                        _coconut_match_check_12 = True  #357 (line in Coconut source)

            if _coconut_match_check_12:  #357 (line in Coconut source)
                token = _coconut_match_set_name_token  #357 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #357 (line in Coconut source)

                return [(float(token.lower().replace("infinity", "inf")), rest),]  #358 (line in Coconut source)

        if not _coconut_match_check_12:  #360 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #360 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("token" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #360 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #360 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("token")  #360 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #360 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_73  #360 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_74  #360 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_75  #360 (line in Coconut source)
                if not _coconut_match_kwargs:  #360 (line in Coconut source)
                    _coconut_match_check_12 = True  #360 (line in Coconut source)
            if _coconut_match_check_12:  #360 (line in Coconut source)
                d = _coconut_match_set_name_d  #360 (line in Coconut source)
                token = _coconut_match_set_name_token  #360 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #360 (line in Coconut source)

                return next(filter(bool, (  #360 (line in Coconut source)
                    [r for con in cons for r in _read_constructor(d, con, rest)]  #361 (line in Coconut source)
                    for cons in _constructors_named(token))), [])  #362 (line in Coconut source)



        if _coconut_match_check_12 is False:  #336 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_token', _coconut_match_args, _coconut_match_kwargs)  #336 (line in Coconut source)




def _read_atom(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #366 (line in Coconut source)
    return [r for token, rest in lex(s) for r in _read_token(d, token, rest)]  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_atom)  #366 (line in Coconut source)


if TYPE_CHECKING:  #370 (line in Coconut source)
    def _read_operators(d: int, x: T.Any, t: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #370 (line in Coconut source)
        """Read any operators (%, :+, and infix constructors) that follow x."""  #370 (line in Coconut source)

        _coconut_case_item_16 = x  #373 (line in Coconut source)
        if _coconut.bool():  #373 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_16, int)  #373 (line in Coconut source)
            _coconut_case_x_6 = _coconut_case_item_16  #373 (line in Coconut source)
            if d <= 7 and _after(["%",], t):  #373 (line in Coconut source)
                return [(_Fraction(_coconut_case_x_6, y), v)  #374 (line in Coconut source)
                    for u in _after(["%",], t)  #375 (line in Coconut source)
                    for y, v in _read_atom(8, u)  #376 (line in Coconut source)
                    if (isinstance)(y, int)]  #377 (line in Coconut source)
        _coconut_case_item_17 = x  #379 (line in Coconut source)
        if _coconut.bool():  #379 (line in Coconut source)
            _coconut_case_x_7 = _coconut_sentinel  #379 (line in Coconut source)
            if d <= 6 and _after([":+",], t):  #379 (line in Coconut source)
                return [(complex(_coconut_case_x_7, y), v)  #380 (line in Coconut source)
                    for u in _after([":+",], t)  #381 (line in Coconut source)
                    for y, v in _reads_prec(7, u)  #382 (line in Coconut source)
                    if (isinstance)(y, (int, float))]  #383 (line in Coconut source)
        _coconut_case_x_8 = _coconut_sentinel  #385 (line in Coconut source)
        return (next)((  #385 (line in Coconut source)
            [(con(_coconut_case_x_8, y), v) for u in after_op for y, v in _reads_prec(prec + 1, u)]  #386 (line in Coconut source)
            for op, (prec, con) in readable_infix_constructors.items()  #387 (line in Coconut source)
            if d <= prec  #388 (line in Coconut source)
            for after_op in (_after([op,], t),)  #389 (line in Coconut source)
            if after_op), [(_coconut_case_x_8, t),])  #390 (line in Coconut source)


else:  #370 (line in Coconut source)
    @_coconut_match_params('0 d, x, t', {"d": 'int', "x": 'T.Any', "t": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #370 (line in Coconut source)
    def _read_operators(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #370 (line in Coconut source)
        """Read any operators (%, :+, and infix constructors) that follow x."""  #370 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #370 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #370 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #370 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #370 (line in Coconut source)
        if not _coconut_match_check_13:  #373 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #373 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("t" in _coconut_match_kwargs)):  #373 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #373 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #373 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t")  #373 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_76  #373 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_78  #373 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_77, int):  #373 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_77  #373 (line in Coconut source)
                    if not _coconut_match_kwargs:  #373 (line in Coconut source)
                        _coconut_match_check_13 = True  #373 (line in Coconut source)
            if _coconut_match_check_13:  #373 (line in Coconut source)
                d = _coconut_match_set_name_d  #373 (line in Coconut source)
                x = _coconut_match_set_name_x  #373 (line in Coconut source)
                t = _coconut_match_set_name_t  #373 (line in Coconut source)
                if d <= 7 and _after(["%",], t):  #373 (line in Coconut source)

                    return [(_Fraction(x, y), v)  #374 (line in Coconut source)
                        for u in _after(["%",], t)  #375 (line in Coconut source)
                        for y, v in _read_atom(8, u)  #376 (line in Coconut source)
                        if (isinstance)(y, int)]  #377 (line in Coconut source)
                else:  #373 (line in Coconut source)
                    _coconut_match_check_13 = False  #373 (line in Coconut source)

        if not _coconut_match_check_13:  #379 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #379 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("t" in _coconut_match_kwargs)):  #379 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #379 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #379 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t")  #379 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_79  #379 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_81  #379 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_80, (int, float)):  #379 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_80  #379 (line in Coconut source)
                    if not _coconut_match_kwargs:  #379 (line in Coconut source)
                        _coconut_match_check_13 = True  #379 (line in Coconut source)
            if _coconut_match_check_13:  #379 (line in Coconut source)
                d = _coconut_match_set_name_d  #379 (line in Coconut source)
                x = _coconut_match_set_name_x  #379 (line in Coconut source)
                t = _coconut_match_set_name_t  #379 (line in Coconut source)
                if d <= 6 and _after([":+",], t):  #379 (line in Coconut source)

                    return [(complex(x, y), v)  #380 (line in Coconut source)
                        for u in _after([":+",], t)  #381 (line in Coconut source)
                        for y, v in _reads_prec(7, u)  #382 (line in Coconut source)
                        if (isinstance)(y, (int, float))]  #383 (line in Coconut source)
                else:  #379 (line in Coconut source)
                    _coconut_match_check_13 = False  #379 (line in Coconut source)

        if not _coconut_match_check_13:  #385 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #385 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("t" in _coconut_match_kwargs)):  #385 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #385 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #385 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t")  #385 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_82  #385 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_83  #385 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_84  #385 (line in Coconut source)
                if not _coconut_match_kwargs:  #385 (line in Coconut source)
                    _coconut_match_check_13 = True  #385 (line in Coconut source)
            if _coconut_match_check_13:  #385 (line in Coconut source)
                d = _coconut_match_set_name_d  #385 (line in Coconut source)
                x = _coconut_match_set_name_x  #385 (line in Coconut source)
                t = _coconut_match_set_name_t  #385 (line in Coconut source)

                return (next)((  #391 (line in Coconut source)
                    [(con(x, y), v) for u in after_op for y, v in _reads_prec(prec + 1, u)]  #386 (line in Coconut source)
                    for op, (prec, con) in readable_infix_constructors.items()  #387 (line in Coconut source)
                    if d <= prec  #388 (line in Coconut source)
                    for after_op in (_after([op,], t),)  #389 (line in Coconut source)
                    if after_op), [(x, t),])  #390 (line in Coconut source)



        if _coconut_match_check_13 is False:  #370 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_operators', _coconut_match_args, _coconut_match_kwargs)  #370 (line in Coconut source)




def _reads_prec(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #394 (line in Coconut source)
    """readsPrec, whose dicts and sets still know the lists that they were read from."""  #395 (line in Coconut source)
    return (  #396 (line in Coconut source)
        [r for x, t in _read_atom(d, s) for r in _read_operators(d, x, t)]  #397 (line in Coconut source)
        or [  #398 (line in Coconut source)
            (x, v)  #399 (line in Coconut source)
            for t in _after(["(",], s)  #400 (line in Coconut source)
            for x, u in _reads_prec(0, t)  #401 (line in Coconut source)
            for v in _after([")",], u)])  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reads_prec)  #394 (line in Coconut source)


@_coconut_tco  #407 (line in Coconut source)
def readsPrec(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #407 (line in Coconut source)
    """
    readsPrec :: Read a => Int -> ReadS a
    -- d is the operator precedence of the enclosing context (0-11)
    """  #411 (line in Coconut source)
    if "fromList" in s:  #414 (line in Coconut source)
        return [(_plain(x), t) for x, t in _reads_prec(d, s)]  #413 (line in Coconut source)
    return _coconut_tail_call_of(_reads_prec)(d, s)  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readsPrec)  #407 (line in Coconut source)


@_coconut_tco  #419 (line in Coconut source)
def reads(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #419 (line in Coconut source)
    """
    reads :: Read a => ReadS a
    """  #422 (line in Coconut source)
    return _coconut_tail_call_of(readsPrec)(0, s)  #423 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reads)  #419 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #426 (line in Coconut source)

def readParen(mandatory: bool, g: ReadS[_coconut_typevar_A_1]) -> ReadS[_coconut_typevar_A_1]:  #426 (line in Coconut source)
    """
    readParen :: Bool -> ReadS a -> ReadS a
    -- readParen(True, g) reads what g reads inside of mandatory parentheses,
    --  and readParen(False, g) inside of optional ones
    """  #431 (line in Coconut source)

    def optional(r: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_1, str])]:  #433 (line in Coconut source)
        return list(g(r)) + list(mandatory_(r))  #434 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(optional, None, lambda: {"str": lambda: str, "_coconut": lambda: _coconut, "_coconut_typevar_A_1": lambda: _coconut_typevar_A_1})  #433 (line in Coconut source)


    def mandatory_(r: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_1, str])]:  #436 (line in Coconut source)
        return [  #437 (line in Coconut source)
            (x, v)  #438 (line in Coconut source)
            for s in _after(["(",], r)  #439 (line in Coconut source)
            for x, t in optional(s)  #440 (line in Coconut source)
            for v in _after([")",], t)]  #441 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(mandatory_, None, lambda: {"str": lambda: str, "_coconut": lambda: _coconut, "_coconut_typevar_A_1": lambda: _coconut_typevar_A_1})  #436 (line in Coconut source)


    return mandatory_ if mandatory else optional  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readParen)  #426 (line in Coconut source)


def readList(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]:  #447 (line in Coconut source)
    """
    readList :: Read a => ReadS [a]
    """  #450 (line in Coconut source)
    return [r for r in reads(s) if (isinstance)(r[0], list)]  #451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readList)  #447 (line in Coconut source)


def _mismatch(x: T.Any, typ: T.Any) -> T.Never:  #454 (line in Coconut source)
    raise ValueError(  #455 (line in Coconut source)
        f"Prelude.read: no parse (expected {getattr(typ, '__name__', typ)} but got {x!r})")  #456 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mismatch)  #454 (line in Coconut source)


@_coconut_tco  #460 (line in Coconut source)
def _convert(x: T.Any, typ: T.Any) -> T.Any:  #460 (line in Coconut source)
    """What was read as x, as a typ."""  #461 (line in Coconut source)
    if typ is None:  #462 (line in Coconut source)
        return _coconut_tail_call_of(_plain)(x)  #463 (line in Coconut source)
    origin, args = type_parts(typ)  #464 (line in Coconut source)
    return _coconut_tail_call_of(_convert_to)(x, origin, args, typ)  #465 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_convert)  #460 (line in Coconut source)


def _is_kind(origin: T.Any, kinds: T.Any) -> bool:  #468 (line in Coconut source)
    return (isinstance)(origin, type) and (issubclass)(origin, kinds)  #469 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_kind)  #468 (line in Coconut source)


if TYPE_CHECKING:  #472 (line in Coconut source)
    @_coconut_tco  #472 (line in Coconut source)
    def _convert_to(x: T.Any, origin: T.Any, args: T.Tuple[T.Any, ...], typ: T.Any) -> T.Any:  #472 (line in Coconut source)
        """_convert, for a type with this origin and these arguments."""  #472 (line in Coconut source)

        if _coconut.bool():  #475 (line in Coconut source)
            return _plain(x)  #475 (line in Coconut source)
        _coconut_case_item_18 = x  #476 (line in Coconut source)
        if _coconut.bool():  #480 (line in Coconut source)
            _coconut_case_x_9 = _coconut_sentinel  #476 (line in Coconut source)
            _coconut_case_origin_0 = origin  #480 (line in Coconut source)
            if (defines)(_coconut_case_origin_0, "__fromList__"):  #480 (line in Coconut source)
                _coconut_where_elem_0 = tuple[args] if len(args) > 1 else args[0] if args else None  # type: ignore  #483 (line in Coconut source)
                # (going through repr takes a float as the number that was written)
                return method(_coconut_case_origin_0, "__fromList__")([_convert(y, _coconut_where_elem_0) for y in _coconut_case_x_9.listed])  #482 (line in Coconut source)

        _coconut_case_item_19 = x  #485 (line in Coconut source)
        if _coconut.bool():  #489 (line in Coconut source)
            _coconut_case_x_10 = _coconut_case_origin_1 = _coconut_sentinel  #485 (line in Coconut source)
            if (defines)(_coconut_case_origin_1, "__fromRational__"):  #489 (line in Coconut source)
                return method(_coconut_case_origin_1, "__fromRational__")(_Fraction(repr(_coconut_case_x_10)))  #491 (line in Coconut source)
        if _coconut.bool():  #492 (line in Coconut source)
            _coconut_case_x_11 = _coconut_sentinel  #492 (line in Coconut source)
            return _convert_to_any(_coconut_case_x_11, args, typ)  #492 (line in Coconut source)
        _coconut_case_item_20 = x  #493 (line in Coconut source)
        if _coconut.bool():  #494 (line in Coconut source)
            _coconut_case_x_12 = _coconut_case_origin_2 = _coconut_sentinel  #493 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_20, bool)  #494 (line in Coconut source)
            _coconut_case_typ_0 = typ  #497 (line in Coconut source)
            if _coconut_case_origin_2 in (int, float, complex):  #497 (line in Coconut source)
                return _mismatch(_coconut_case_x_12, _coconut_case_typ_0)  #498 (line in Coconut source)
        _coconut_case_item_21 = x  #499 (line in Coconut source)
        if _coconut.bool():  #500 (line in Coconut source)
            _coconut_case_x_13 = _coconut_case_origin_3 = _coconut_sentinel  #499 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_21, int)  #500 (line in Coconut source)
            if _is_kind(_coconut_case_origin_3, (float, _Fraction)):  #503 (line in Coconut source)
                return _coconut_case_origin_3(_coconut_case_x_13)  #503 (line in Coconut source)
        _coconut_case_item_22 = x  #505 (line in Coconut source)
        if _coconut.bool():  #509 (line in Coconut source)
            _coconut_case_x_14 = _coconut_case_origin_4 = _coconut_sentinel  #505 (line in Coconut source)
            if _is_kind(_coconut_case_origin_4, complex):  #509 (line in Coconut source)
                return complex(_coconut_case_x_14)  #509 (line in Coconut source)
        _coconut_case_item_23 = x  #511 (line in Coconut source)
        if _coconut.bool():  #515 (line in Coconut source)
            _coconut_case_x_15 = _coconut_case_origin_5 = _coconut_sentinel  #511 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_23, int)  #515 (line in Coconut source)
            _coconut_case_typ_1 = typ  #515 (line in Coconut source)
            if _is_kind(_coconut_case_origin_5, int) and _coconut_case_origin_5 not in (int, bool):  #515 (line in Coconut source)
                try:  #517 (line in Coconut source)
                    return _coconut_case_origin_5(_coconut_case_x_15)  #518 (line in Coconut source)
                except (ArithmeticError, ValueError):  #519 (line in Coconut source)
                    _mismatch(_coconut_case_x_15, _coconut_case_typ_1)  #520 (line in Coconut source)
                # Python has several types for what Haskell would write as a list

                return None  #511 (line in Coconut source)
        _coconut_case_item_24 = x  #522 (line in Coconut source)
        _coconut_case_item_25 = origin  #522 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #522 (line in Coconut source)
        _coconut_case_item_26 = args  #522 (line in Coconut source)
        if _coconut.bool():  #523 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_24, list)  #523 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_26, _coconut.abc.Sequence)  #522 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_26) == 2  #522 (line in Coconut source)
            _coconut_case_item_27 = _coconut_case_item_26[1]  # pyright: ignore[reportGeneralTypeIssues]  #522 (line in Coconut source)
            _coconut_case_x_16 = _coconut_case_item_24  #522 (line in Coconut source)
            _coconut_case_elem_0 = _coconut_case_item_26[0]  # pyright: ignore[reportGeneralTypeIssues]  #522 (line in Coconut source)
            return tuple((_convert(y, _coconut_case_elem_0) for y in _coconut_case_x_16))  #527 (line in Coconut source)
        _coconut_case_item_28 = origin  #528 (line in Coconut source)
        if _coconut.bool():  #528 (line in Coconut source)
            _coconut_case_x_17 = _coconut_case_args_0 = _coconut_sentinel  #528 (line in Coconut source)
            _coconut_case_typ_2 = typ  #528 (line in Coconut source)
            if type(_coconut_case_x_17) is tuple and _coconut_case_args_0 and _coconut_case_args_0[-1] is not ...:  #528 (line in Coconut source)
                return tuple(map(_convert, _coconut_case_x_17, _coconut_case_args_0)) if len(_coconut_case_x_17) == len(_coconut_case_args_0) else _mismatch(_coconut_case_x_17, _coconut_case_typ_2)  #529 (line in Coconut source)
        _coconut_case_item_29 = x  #530 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #530 (line in Coconut source)
        _coconut_case_item_30 = args  #530 (line in Coconut source)
        if _coconut.bool():  #530 (line in Coconut source)
            _coconut_case_origin_6 = _coconut_sentinel  #530 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_29, list)  #530 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_30, _coconut.abc.Sequence)  #530 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_30) == 1  #530 (line in Coconut source)
            _coconut_case_x_18 = _coconut_case_item_29  #530 (line in Coconut source)
            _coconut_case_elem_1 = _coconut_case_item_30[0]  # pyright: ignore[reportGeneralTypeIssues]  #530 (line in Coconut source)
            if _is_kind(list, _coconut_case_origin_6):  #534 (line in Coconut source)
                return [_convert(y, _coconut_case_elem_1) for y in _coconut_case_x_18]  #535 (line in Coconut source)
        # (the items of a set of pairs look like those of a dict)
        _coconut_case_item_31 = x  #537 (line in Coconut source)
        if _coconut.bool():  #541 (line in Coconut source)
            _coconut_case_x_19 = _coconut_case_origin_7 = _coconut_case_args_1 = _coconut_sentinel  #537 (line in Coconut source)
            if _is_kind(_coconut_case_origin_7, _Set):  #541 (line in Coconut source)
                return (  #543 (line in Coconut source)
                    (frozenset if _coconut_case_origin_7 is frozenset else ident))(  #544 (line in Coconut source)
                    {_convert(y, elem) for y in _coconut_case_x_19.listed for elem in _coconut_case_args_1 or (None,)})  #543 (line in Coconut source)
        _coconut_case_item_32 = x  #546 (line in Coconut source)
        if _coconut.bool():  #546 (line in Coconut source)
            _coconut_case_x_20 = _coconut_case_origin_8 = _coconut_case_args_2 = _coconut_sentinel  #546 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_32, dict)  #546 (line in Coconut source)
            if _is_kind(_coconut_case_origin_8, _Mapping):  #546 (line in Coconut source)
                _coconut_where_key_0, _coconut_where_value_0 = _coconut_case_args_2 or (None, None)  #550 (line in Coconut source)
                return (  #547 (line in Coconut source)
                    (frozendict if _coconut_case_origin_8 is frozendict else ident))(  #548 (line in Coconut source)
                    {_convert(k, _coconut_where_key_0): _convert(v, _coconut_where_value_0) for k, v in _coconut_case_x_20.items()})  #547 (line in Coconut source)

        _coconut_case_x_21 = _coconut_case_origin_9 = _coconut_case_args_3 = _coconut_sentinel  #551 (line in Coconut source)
        if (hasattr)(_coconut_case_x_21, "_fields") and _is_kind(type(_coconut_case_x_21), _coconut_case_origin_9):  #551 (line in Coconut source)
            return type(_coconut_case_x_21)(  #552 (line in Coconut source)
                *map(_convert, tuple.__iter__(_coconut_case_x_21), _types_of_fields(type(_coconut_case_x_21), _coconut_case_args_3, _coconut_case_origin_9)))  #553 (line in Coconut source)
        _coconut_case_item_33 = origin  #555 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(type, _coconut.typing.cast(type, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #555 (line in Coconut source)
        if _coconut.bool():  #559 (line in Coconut source)
            _coconut_case_x_22 = _coconut_case_origin_10 = _coconut_sentinel  #555 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_33, _coconut_case_instance_2)  #559 (line in Coconut source)
            _coconut_case_typ_3 = typ  #559 (line in Coconut source)
            if not getattr(_coconut_case_origin_10, "_is_protocol", False):  #559 (line in Coconut source)
                return _coconut_case_x_22 if (isinstance)(_coconut_case_x_22, _coconut_case_origin_10) else _mismatch(_coconut_case_x_22, _coconut_case_typ_3)  #561 (line in Coconut source)
        # a type variable, or something else that a value can't be checked against
        _coconut_case_x_23 = _coconut_sentinel  #563 (line in Coconut source)
        return _plain(_coconut_case_x_23)  #563 (line in Coconut source)


else:  #472 (line in Coconut source)
    @_coconut_tco  #472 (line in Coconut source)
    @_coconut_match_params('0 x, origin, args, typ', {"x": 'T.Any', "origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "typ": 'T.Any', "return": 'T.Any'})  #472 (line in Coconut source)
    def _convert_to(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #472 (line in Coconut source)
        """_convert, for a type with this origin and these arguments."""  #472 (line in Coconut source)

        _coconut_match_check_14 = False  # type: _coconut.bool  #472 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #472 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #472 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #472 (line in Coconut source)
        if not _coconut_match_check_14:  #475 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs):  #475 (line in Coconut source)
                if _coconut_match_args[1] == T.Any:  #475 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #475 (line in Coconut source)
                    if not _coconut_match_kwargs:  #475 (line in Coconut source)
                        _coconut_match_check_14 = True  #475 (line in Coconut source)
            if _coconut_match_check_14:  #475 (line in Coconut source)
                x = _coconut_match_set_name_x  #475 (line in Coconut source)

                return _coconut_tail_call_of(_plain)(x)  #475 (line in Coconut source)

        if not _coconut_match_check_14:  #476 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #476 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (_ListedDict, _ListedSet)):  #476 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #476 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #476 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[2]  #476 (line in Coconut source)
                    if not _coconut_match_kwargs:  #476 (line in Coconut source)
                        _coconut_match_check_14 = True  #476 (line in Coconut source)
            if _coconut_match_check_14:  #476 (line in Coconut source)
                x = _coconut_match_set_name_x  #476 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #476 (line in Coconut source)
                args = _coconut_match_set_name_args  #476 (line in Coconut source)
                if (defines)(origin, "__fromList__"):  #480 (line in Coconut source)

                    _coconut_where_elem_0 = tuple[args] if len(args) > 1 else args[0] if args else None  # type: ignore  #483 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__fromList__"))([_convert(y, _coconut_where_elem_0) for y in x.listed])  #482 (line in Coconut source)

                else:  #480 (line in Coconut source)
                    _coconut_match_check_14 = False  #476 (line in Coconut source)

        if not _coconut_match_check_14:  #485 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #485 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (int, float)):  #485 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #485 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #485 (line in Coconut source)
                    if not _coconut_match_kwargs:  #485 (line in Coconut source)
                        _coconut_match_check_14 = True  #485 (line in Coconut source)
            if _coconut_match_check_14:  #485 (line in Coconut source)
                x = _coconut_match_set_name_x  #485 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #485 (line in Coconut source)
                if (defines)(origin, "__fromRational__"):  #489 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__fromRational__"))(_Fraction(repr(x)))  #491 (line in Coconut source)
                else:  #489 (line in Coconut source)
                    _coconut_match_check_14 = False  #485 (line in Coconut source)

        if not _coconut_match_check_14:  #492 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #492 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("x" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("typ" in _coconut_match_kwargs)):  #492 (line in Coconut source)
                if _coconut_match_args[1] == T.Union:  #492 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #492 (line in Coconut source)
                    _coconut_match_temp_85 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #492 (line in Coconut source)
                    _coconut_match_temp_86 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("typ")  #492 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_85  #492 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_match_temp_86  #492 (line in Coconut source)
                    if not _coconut_match_kwargs:  #492 (line in Coconut source)
                        _coconut_match_check_14 = True  #492 (line in Coconut source)
            if _coconut_match_check_14:  #492 (line in Coconut source)
                x = _coconut_match_set_name_x  #492 (line in Coconut source)
                args = _coconut_match_set_name_args  #492 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #492 (line in Coconut source)

                return _coconut_tail_call_of(_convert_to_any)(x, args, typ)  #492 (line in Coconut source)

        if not _coconut_match_check_14:  #493 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #493 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("typ" in _coconut_match_kwargs)):  #493 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], bool):  #493 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #493 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #493 (line in Coconut source)
                    _coconut_match_temp_87 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("typ")  #493 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_match_temp_87  #493 (line in Coconut source)
                    if not _coconut_match_kwargs:  #493 (line in Coconut source)
                        _coconut_match_check_14 = True  #493 (line in Coconut source)
            if _coconut_match_check_14:  #493 (line in Coconut source)
                x = _coconut_match_set_name_x  #493 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #493 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #493 (line in Coconut source)
                if origin in (int, float, complex):  #497 (line in Coconut source)

                    return _coconut_tail_call_of(_mismatch)(x, typ)  #498 (line in Coconut source)
                else:  #497 (line in Coconut source)
                    _coconut_match_check_14 = False  #493 (line in Coconut source)

        if not _coconut_match_check_14:  #499 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #499 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #499 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], int):  #499 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #499 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #499 (line in Coconut source)
                    if not _coconut_match_kwargs:  #499 (line in Coconut source)
                        _coconut_match_check_14 = True  #499 (line in Coconut source)
            if _coconut_match_check_14:  #499 (line in Coconut source)
                x = _coconut_match_set_name_x  #499 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #499 (line in Coconut source)
                if _is_kind(origin, (float, _Fraction)):  #503 (line in Coconut source)

                    return _coconut_tail_call_of(origin)(x)  #503 (line in Coconut source)
                else:  #503 (line in Coconut source)
                    _coconut_match_check_14 = False  #499 (line in Coconut source)

        if not _coconut_match_check_14:  #505 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #505 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #505 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (int, float)):  #505 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #505 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #505 (line in Coconut source)
                    if not _coconut_match_kwargs:  #505 (line in Coconut source)
                        _coconut_match_check_14 = True  #505 (line in Coconut source)
            if _coconut_match_check_14:  #505 (line in Coconut source)
                x = _coconut_match_set_name_x  #505 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #505 (line in Coconut source)
                if _is_kind(origin, complex):  #509 (line in Coconut source)

                    return _coconut_tail_call_of(complex)(x)  #509 (line in Coconut source)
                else:  #509 (line in Coconut source)
                    _coconut_match_check_14 = False  #505 (line in Coconut source)

        if not _coconut_match_check_14:  #511 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #511 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("typ" in _coconut_match_kwargs)):  #511 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], int):  #511 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #511 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #511 (line in Coconut source)
                    _coconut_match_temp_88 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("typ")  #511 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_match_temp_88  #511 (line in Coconut source)
                    if not _coconut_match_kwargs:  #511 (line in Coconut source)
                        _coconut_match_check_14 = True  #511 (line in Coconut source)
            if _coconut_match_check_14:  #511 (line in Coconut source)
                x = _coconut_match_set_name_x  #511 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #511 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #511 (line in Coconut source)
                if _is_kind(origin, int) and origin not in (int, bool):  #515 (line in Coconut source)

                    try:  #517 (line in Coconut source)
                        return origin(x)  #518 (line in Coconut source)
                    except (ArithmeticError, ValueError):  #519 (line in Coconut source)
                        _mismatch(x, typ)  #520 (line in Coconut source)

                else:  #515 (line in Coconut source)
                    _coconut_match_check_14 = False  #511 (line in Coconut source)

        if not _coconut_match_check_14:  #522 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #522 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs):  #522 (line in Coconut source)
                if (  #522 (line in Coconut source)
                    (isinstance)(_coconut_match_args[0], list)) and (_coconut_match_args[1] == tuple):  #523 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #522 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_args[2]  #522 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_89, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_89, _coconut.list) or _coconut.isinstance(_coconut_match_temp_89, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_89) == 2):  #522 (line in Coconut source)
                        _coconut_match_set_name_elem = _coconut_match_temp_89[0]  #522 (line in Coconut source)
                        if _coconut_match_temp_89[1] == ...:  #522 (line in Coconut source)
                            if not _coconut_match_kwargs:  #522 (line in Coconut source)
                                _coconut_match_check_14 = True  #522 (line in Coconut source)
            if _coconut_match_check_14:  #522 (line in Coconut source)
                x = _coconut_match_set_name_x  #522 (line in Coconut source)
                elem = _coconut_match_set_name_elem  #522 (line in Coconut source)
                if _coconut_match_check_14 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_89, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_89, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_89, _coconut.str_like_types)):  #522 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(x `isinstance` list, ==tuple, (elem, ==...), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #522 (line in Coconut source)

                return tuple((_convert(y, elem) for y in x))  #527 (line in Coconut source)

        if not _coconut_match_check_14:  #528 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #528 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("x" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("typ" in _coconut_match_kwargs)):  #528 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #528 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #528 (line in Coconut source)
                    _coconut_match_temp_90 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #528 (line in Coconut source)
                    _coconut_match_temp_91 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("typ")  #528 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_90  #528 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_match_temp_91  #528 (line in Coconut source)
                    if not _coconut_match_kwargs:  #528 (line in Coconut source)
                        _coconut_match_check_14 = True  #528 (line in Coconut source)
            if _coconut_match_check_14:  #528 (line in Coconut source)
                x = _coconut_match_set_name_x  #528 (line in Coconut source)
                args = _coconut_match_set_name_args  #528 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #528 (line in Coconut source)
                if type(x) is tuple and args and args[-1] is not ...:  #528 (line in Coconut source)

                    if len(x) == len(args):  #529 (line in Coconut source)
                        return tuple(map(_convert, x, args))  #529 (line in Coconut source)
                    return _coconut_tail_call_of(_mismatch)(x, typ)  #529 (line in Coconut source)
                else:  #528 (line in Coconut source)
                    _coconut_match_check_14 = False  #528 (line in Coconut source)

        if not _coconut_match_check_14:  #530 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #530 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #530 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], list):  #530 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #530 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #530 (line in Coconut source)
                    _coconut_match_temp_92 = _coconut_match_args[2]  #530 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_92, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_92, _coconut.list) or _coconut.isinstance(_coconut_match_temp_92, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_92) == 1):  #530 (line in Coconut source)
                        _coconut_match_set_name_elem = _coconut_match_temp_92[0]  #530 (line in Coconut source)
                        if not _coconut_match_kwargs:  #530 (line in Coconut source)
                            _coconut_match_check_14 = True  #530 (line in Coconut source)
            if _coconut_match_check_14:  #530 (line in Coconut source)
                x = _coconut_match_set_name_x  #530 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #530 (line in Coconut source)
                elem = _coconut_match_set_name_elem  #530 (line in Coconut source)
                if _is_kind(list, origin):  #534 (line in Coconut source)
                    if _coconut_match_check_14 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_92, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_92, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_92, _coconut.str_like_types)):  #530 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(x `isinstance` list, origin, (elem,), _ if _is_kind(list, origin))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #530 (line in Coconut source)

                    return [_convert(y, elem) for y in x]  #535 (line in Coconut source)

                else:  #534 (line in Coconut source)
                    _coconut_match_check_14 = False  #530 (line in Coconut source)

        if not _coconut_match_check_14:  #537 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #537 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #537 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (_ListedDict, _ListedSet)):  #537 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #537 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #537 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[2]  #537 (line in Coconut source)
                    if not _coconut_match_kwargs:  #537 (line in Coconut source)
                        _coconut_match_check_14 = True  #537 (line in Coconut source)
            if _coconut_match_check_14:  #537 (line in Coconut source)
                x = _coconut_match_set_name_x  #537 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #537 (line in Coconut source)
                args = _coconut_match_set_name_args  #537 (line in Coconut source)
                if _is_kind(origin, _Set):  #541 (line in Coconut source)

                    return _coconut_tail_call_of(((frozenset if origin is frozenset else ident)))(  #544 (line in Coconut source)
                        {_convert(y, elem) for y in x.listed for elem in args or (None,)})  #543 (line in Coconut source)
                else:  #541 (line in Coconut source)
                    _coconut_match_check_14 = False  #537 (line in Coconut source)

        if not _coconut_match_check_14:  #546 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #546 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #546 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], dict):  #546 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #546 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #546 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[2]  #546 (line in Coconut source)
                    if not _coconut_match_kwargs:  #546 (line in Coconut source)
                        _coconut_match_check_14 = True  #546 (line in Coconut source)
            if _coconut_match_check_14:  #546 (line in Coconut source)
                x = _coconut_match_set_name_x  #546 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #546 (line in Coconut source)
                args = _coconut_match_set_name_args  #546 (line in Coconut source)
                if _is_kind(origin, _Mapping):  #546 (line in Coconut source)

                    _coconut_where_key_0, _coconut_where_value_0 = args or (None, None)  #550 (line in Coconut source)
                    return _coconut_tail_call_of(((frozendict if origin is frozendict else ident)))(  #548 (line in Coconut source)
                        {_convert(k, _coconut_where_key_0): _convert(v, _coconut_where_value_0) for k, v in x.items()})  #547 (line in Coconut source)

                else:  #546 (line in Coconut source)
                    _coconut_match_check_14 = False  #546 (line in Coconut source)

        if not _coconut_match_check_14:  #551 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #551 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #551 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #551 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #551 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[2]  #551 (line in Coconut source)
                if not _coconut_match_kwargs:  #551 (line in Coconut source)
                    _coconut_match_check_14 = True  #551 (line in Coconut source)
            if _coconut_match_check_14:  #551 (line in Coconut source)
                x = _coconut_match_set_name_x  #551 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #551 (line in Coconut source)
                args = _coconut_match_set_name_args  #551 (line in Coconut source)
                if (hasattr)(x, "_fields") and _is_kind(type(x), origin):  #551 (line in Coconut source)

                    return _coconut_tail_call_of(type(x))(  #552 (line in Coconut source)
                        *map(_convert, tuple.__iter__(x), _types_of_fields(type(x), args, origin)))  #553 (line in Coconut source)
                else:  #551 (line in Coconut source)
                    _coconut_match_check_14 = False  #551 (line in Coconut source)

        if not _coconut_match_check_14:  #555 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #555 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("typ" in _coconut_match_kwargs)):  #555 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #555 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("typ")  #555 (line in Coconut source)
                if (isinstance)(_coconut_match_args[1], type):  #555 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #555 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_match_temp_93  #555 (line in Coconut source)
                    if not _coconut_match_kwargs:  #555 (line in Coconut source)
                        _coconut_match_check_14 = True  #555 (line in Coconut source)
            if _coconut_match_check_14:  #555 (line in Coconut source)
                x = _coconut_match_set_name_x  #555 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #555 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #555 (line in Coconut source)
                if not getattr(origin, "_is_protocol", False):  #559 (line in Coconut source)

                    if (isinstance)(x, origin):  #561 (line in Coconut source)
                        return x  #561 (line in Coconut source)
                    return _coconut_tail_call_of(_mismatch)(x, typ)  #561 (line in Coconut source)

                else:  #559 (line in Coconut source)
                    _coconut_match_check_14 = False  #555 (line in Coconut source)

        if not _coconut_match_check_14:  #563 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #563 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs):  #563 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #563 (line in Coconut source)
                if not _coconut_match_kwargs:  #563 (line in Coconut source)
                    _coconut_match_check_14 = True  #563 (line in Coconut source)
            if _coconut_match_check_14:  #563 (line in Coconut source)
                x = _coconut_match_set_name_x  #563 (line in Coconut source)

                return _coconut_tail_call_of(_plain)(x)  #563 (line in Coconut source)



        if _coconut_match_check_14 is False:  #472 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _convert_to', _coconut_match_args, _coconut_match_kwargs)  #472 (line in Coconut source)




def _convert_to_any(x: T.Any, types: T.Tuple[T.Any, ...], typ: T.Any) -> T.Any:  #566 (line in Coconut source)
    """What was read as x, as the type of a union that needs no conversion, or else as the first that fits."""  #567 (line in Coconut source)
    converted = [r.result for r in (safe_call(_convert, x, tp) for tp in types) if r]  #568 (line in Coconut source)
    if not converted:  #569 (line in Coconut source)
        _mismatch(x, typ)  #570 (line in Coconut source)
    return next((y for y in converted if type(y) is type(x) and y == x), converted[0])  #571 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_convert_to_any)  #566 (line in Coconut source)


def _types_of_fields(  #574 (line in Coconut source)
    cls: T.Any,  #575 (line in Coconut source)
    args: T.Tuple[T.Any, ...],  #576 (line in Coconut source)
    owner: T.Any  #577 (line in Coconut source)
    ) -> T.Tuple[T.Any, ...]:  #578 (line in Coconut source)
    """The types of cls's fields, or None for each if its annotations can't be resolved (as for a local type)."""  #579 (line in Coconut source)
    types = safe_call(field_types, cls, args, owner).result_or(None)  #580 (line in Coconut source)
    return (None,) * len(cls._fields) if types is None else tuple(types.values())  #581 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_types_of_fields)  #574 (line in Coconut source)


if TYPE_CHECKING:  #584 (line in Coconut source)
    @_coconut_tco  #584 (line in Coconut source)
    def _reads_as(typ: T.Any, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #584 (line in Coconut source)
        """reads, for a type that might have a Read instance: its own __readsPrec__(d, s)."""  #584 (line in Coconut source)

        _coconut_case_typ_4 = typ  #587 (line in Coconut source)
        if _coconut_case_typ_4 is not None and (defines)(unalias(_coconut_case_typ_4), "__readsPrec__"):  #589 (line in Coconut source)
            return method(unalias(_coconut_case_typ_4), "__readsPrec__")(0, s)  #590 (line in Coconut source)
        return _reads_prec(0, s)  #591 (line in Coconut source)


else:  #584 (line in Coconut source)
    @_coconut_tco  #584 (line in Coconut source)
    @_coconut_match_params('0 typ, s', {"typ": 'T.Any', "s": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #584 (line in Coconut source)
    def _reads_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #584 (line in Coconut source)
        """reads, for a type that might have a Read instance: its own __readsPrec__(d, s)."""  #584 (line in Coconut source)

        _coconut_match_check_15 = False  # type: _coconut.bool  #584 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #584 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #584 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #584 (line in Coconut source)
        if not _coconut_match_check_15:  #587 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #587 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("typ" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #587 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("typ")  #587 (line in Coconut source)
                _coconut_match_temp_95 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #587 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_match_temp_94  #587 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_95  #587 (line in Coconut source)
                if not _coconut_match_kwargs:  #587 (line in Coconut source)
                    _coconut_match_check_15 = True  #587 (line in Coconut source)
            if _coconut_match_check_15:  #587 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #587 (line in Coconut source)
                s = _coconut_match_set_name_s  #587 (line in Coconut source)
                if typ is not None and (defines)(unalias(typ), "__readsPrec__"):  #589 (line in Coconut source)

                    return _coconut_tail_call_of(method(unalias(typ), "__readsPrec__"))(0, s)  #590 (line in Coconut source)
                else:  #589 (line in Coconut source)
                    _coconut_match_check_15 = False  #587 (line in Coconut source)

        if not _coconut_match_check_15:  #591 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #591 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #591 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #591 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_96  #591 (line in Coconut source)
                if not _coconut_match_kwargs:  #591 (line in Coconut source)
                    _coconut_match_check_15 = True  #591 (line in Coconut source)
            if _coconut_match_check_15:  #591 (line in Coconut source)
                s = _coconut_match_set_name_s  #591 (line in Coconut source)

                return _coconut_tail_call_of(_reads_prec)(0, s)  #591 (line in Coconut source)



        if _coconut_match_check_15 is False:  #584 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _reads_as', _coconut_match_args, _coconut_match_kwargs)  #584 (line in Coconut source)




if TYPE_CHECKING:  #594 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #594 (line in Coconut source)
    @_coconut.typing.overload  #594 (line in Coconut source)
    @_coconut_tco  #594 (line in Coconut source)
    def read(s: str) -> T.Any:  #594 (line in Coconut source)
        """
    read :: Read a => String -> a
    -- read(s) parses s as Haskell syntax (see Read); read(s, T) also
    --  checks that the result is a T, converting the numbers and containers
    --  in it if necessary (e.g. read("1", float) == 1.0, and read("Just [1]",
    --  Maybe[T.List[float]]) == Just([1.0])). A type can read itself, with a static
    --  method __readsPrec__(d, s) that's a ReadS.
    """  #594 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #594 (line in Coconut source)
    @_coconut.typing.overload  #594 (line in Coconut source)
    @_coconut_tco  #594 (line in Coconut source)
    def read(s: str, typ: TypeForm[_coconut_typevar_A_2]) -> _coconut_typevar_A_2:  #594 (line in Coconut source)
        """
    read :: Read a => String -> a
    -- read(s) parses s as Haskell syntax (see Read); read(s, T) also
    --  checks that the result is a T, converting the numbers and containers
    --  in it if necessary (e.g. read("1", float) == 1.0, and read("Just [1]",
    --  Maybe[T.List[float]]) == Just([1.0])). A type can read itself, with a static
    --  method __readsPrec__(d, s) that's a ReadS.
    """  #594 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #594 (line in Coconut source)
    @_coconut_tco  #594 (line in Coconut source)
    def read(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #594 (line in Coconut source)
        """
    read :: Read a => String -> a
    -- read(s) parses s as Haskell syntax (see Read); read(s, T) also
    --  checks that the result is a T, converting the numbers and containers
    --  in it if necessary (e.g. read("1", float) == 1.0, and read("Just [1]",
    --  Maybe[T.List[float]]) == Just([1.0])). A type can read itself, with a static
    --  method __readsPrec__(d, s) that's a ReadS.
    """  #594 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #594 (line in Coconut source)
else:  #594 (line in Coconut source)
    @_coconut_tco  #594 (line in Coconut source)
    @_coconut_match_params('0 s, typ=None')  #594 (line in Coconut source)
    def read(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #594 (line in Coconut source)
        """
    read :: Read a => String -> a
    -- read(s) parses s as Haskell syntax (see Read); read(s, T) also
    --  checks that the result is a T, converting the numbers and containers
    --  in it if necessary (e.g. read("1", float) == 1.0, and read("Just [1]",
    --  Maybe[T.List[float]]) == Just([1.0])). A type can read itself, with a static
    --  method __readsPrec__(d, s) that's a ReadS.
    """  #594 (line in Coconut source)

        _coconut_match_check_16 = False  # type: _coconut.bool  #594 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #594 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #594 (line in Coconut source)
        if not _coconut_match_check_16:  #605 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "typ" in _coconut_match_kwargs)):  #605 (line in Coconut source)
                _coconut_match_temp_97 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #605 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ") if "typ" in _coconut_match_kwargs else _coconut_sentinel  #605 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_97  #605 (line in Coconut source)
                if _coconut_match_temp_98 is _coconut_sentinel:  #605 (line in Coconut source)
                    _coconut_match_temp_98 = None  #605 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_match_temp_98  #605 (line in Coconut source)
                if not _coconut_match_kwargs:  #605 (line in Coconut source)
                    _coconut_match_check_16 = True  #605 (line in Coconut source)
            if _coconut_match_check_16:  #605 (line in Coconut source)
                s = _coconut_match_set_name_s  #605 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #605 (line in Coconut source)

                _coconut_case_match_to_0 = [x for x, t in _reads_as(typ, s) if lex(t) == [("", ""),]]  #606 (line in Coconut source)
                _coconut_case_match_check_0 = False  # type: _coconut.bool  #607 (line in Coconut source)
                if TYPE_CHECKING:  #607 (line in Coconut source)
                    _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #607 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #607 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #607 (line in Coconut source)
                    x = _coconut_sentinel  #607 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #607 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_case_match_to_0[0]  #607 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #607 (line in Coconut source)
                if _coconut_case_match_check_0:  #607 (line in Coconut source)
                    x = _coconut_match_set_name_x  #607 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #607 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [x]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #607 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #607 (line in Coconut source)
                    return _coconut_tail_call_of(_convert)(x, typ)  #608 (line in Coconut source)
                if _coconut_case_match_check_0 is False:  #609 (line in Coconut source)
                    if TYPE_CHECKING:  #609 (line in Coconut source)
                        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #609 (line in Coconut source)
                        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #609 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #609 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #609 (line in Coconut source)
                    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #609 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case []\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #609 (line in Coconut source)
                    if _coconut_case_match_check_0 is True:  #609 (line in Coconut source)
                        raise ValueError("Prelude.read: no parse")  #610 (line in Coconut source)
                if _coconut_case_match_check_0 is False:  #611 (line in Coconut source)
                    if TYPE_CHECKING:  #611 (line in Coconut source)
                        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #611 (line in Coconut source)
                    several = _coconut_case_match_to_0  #611 (line in Coconut source)
                    return _coconut_tail_call_of(_only)([  #612 (line in Coconut source)
                            r.result  #614 (line in Coconut source)
                            for r in (safe_call(_convert, x, typ) for x in several)  #615 (line in Coconut source)
                            if r])  #616 (line in Coconut source)



        if _coconut_match_check_16 is False:  #594 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def read[A]', _coconut_match_args, _coconut_match_kwargs)  #594 (line in Coconut source)




def _only(xs: T.List[T.Any]) -> T.Any:  #621 (line in Coconut source)
    """The one of several parses that's of the type that was asked for."""  #622 (line in Coconut source)
    if len(xs) != 1:  #623 (line in Coconut source)
        raise ValueError("Prelude.read: ambiguous parse")  #624 (line in Coconut source)
    return xs[0]  #625 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_only)  #621 (line in Coconut source)


__all__ = [  #628 (line in Coconut source)
    "Read",  #629 (line in Coconut source)
    "ReadS",  #630 (line in Coconut source)
    "lexDigits",  #631 (line in Coconut source)
    "readLitChar",  #632 (line in Coconut source)
    "lexLitChar",  #633 (line in Coconut source)
    "lex",  #634 (line in Coconut source)
    "readsPrec",  #635 (line in Coconut source)
    "reads",  #636 (line in Coconut source)
    "readParen",  #637 (line in Coconut source)
    "readList",  #638 (line in Coconut source)
    "read"]  #639 (line in Coconut source)
