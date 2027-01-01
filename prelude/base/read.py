#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf21baed5

# Compiled with Coconut version 3.4.0-post_dev140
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
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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
from prelude.base.deriving import constructors_of  #10 (line in Coconut source)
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
    if ((_coconut.isinstance(_coconut_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_to_0) == 1):  #206 (line in Coconut source)
        _coconut_match_temp_24 = _coconut_match_to_0[0]  #206 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_24, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_24) == 2) and (_coconut_match_temp_24[0] == token):  #206 (line in Coconut source)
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
    pairs = all(((_coconut.isinstance)(x, tuple) and len(x) == 2 for x in items))  #243 (line in Coconut source)
    found = (  #244 (line in Coconut source)
        _ListedDict(items)  #245 (line in Coconut source)
        if pairs  #246 (line in Coconut source)
        else _ListedSet((tuple(x) if (_coconut.isinstance)(x, list) else x for x in items)))  #247 (line in Coconut source)
    found.listed = items  # NOQA (setting the field of a new object)  #249 (line in Coconut source)
    return found  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_list)  #241 (line in Coconut source)


class _Choice():  #253 (line in Coconut source)
    """
    What a constructor's name could be, if several types have one with that
    name. Keeping these together where they are, rather than reading everything
    around them once for each, is what makes reading take linear time.
    """  #258 (line in Coconut source)

    def __init__(self, options: T.List[T.Any]) -> None:  #260 (line in Coconut source)
        self.options = options  # NOQA (this is where it's defined)  #261 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (this is where it's defined)  #261 (line in Coconut source)

class _Ambiguous(ValueError):  #264 (line in Coconut source)
    """More than one of the options of a _Choice fits."""  #265 (line in Coconut source)


def _ambiguous() -> T.Never:  #268 (line in Coconut source)
    raise _Ambiguous("Prelude.read: ambiguous parse")  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ambiguous)  #268 (line in Coconut source)


def _chosen(results: _coconut.typing.Sequence[T.Any]) -> _coconut.typing.Sequence[T.Any]:  #272 (line in Coconut source)
    """Put together those of some parses that end at the same place."""  #273 (line in Coconut source)
    return [  #274 (line in Coconut source)
        (xs[0] if len(xs) == 1 else _Choice(xs), ends[0][1])  #275 (line in Coconut source)
        for ends in collectby(_coconut_base_compose(_coconut.operator.itemgetter((1)), (len, 0, False)), results).values()  #276 (line in Coconut source)
        for xs in ([x for x, _ in ends],)  #277 (line in Coconut source)
        ] if len(results) > 1 else results  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chosen)  #272 (line in Coconut source)


if TYPE_CHECKING:  #281 (line in Coconut source)
    @_coconut_tco  #281 (line in Coconut source)
    def _plain(x: T.Any) -> T.Any:  #281 (line in Coconut source)
        """What was read, with ordinary dicts and sets."""  #281 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(_ListedDict, _coconut.typing.cast(_ListedDict, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #284 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #284 (line in Coconut source)
            _coconut_case_x_0 = x  #284 (line in Coconut source)
            return {_plain(k): _plain(v) for k, v in _coconut_case_x_0.items()}  #284 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(_ListedSet, _coconut.typing.cast(_ListedSet, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #285 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #285 (line in Coconut source)
            _coconut_case_x_1 = x  #285 (line in Coconut source)
            return set(map(_plain, _coconut_case_x_1))  #285 (line in Coconut source)
        if _coconut.isinstance(x, list):  #286 (line in Coconut source)
            _coconut_case_x_2 = x  #286 (line in Coconut source)
            return [_plain(y) for y in _coconut_case_x_2]  #286 (line in Coconut source)
        _coconut_case_x_3 = x  #287 (line in Coconut source)
        if type(_coconut_case_x_3) is tuple:  #287 (line in Coconut source)
            return tuple(map(_plain, _coconut_case_x_3))  #287 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(_Choice, _coconut.typing.cast(_Choice, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #288 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #288 (line in Coconut source)
            return _ambiguous()  #288 (line in Coconut source)
        _coconut_case_item_13 = x  #289 (line in Coconut source)
        if _coconut.bool():  #291 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #289 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, tuple)  #291 (line in Coconut source)
            if (hasattr)(_coconut_case_x_4, "_fields"):  #291 (line in Coconut source)
                return type(_coconut_case_x_4)(*map(_plain, tuple.__iter__(_coconut_case_x_4)))  #292 (line in Coconut source)
        _coconut_case_x_5 = _coconut_sentinel  #293 (line in Coconut source)
        return _coconut_case_x_5  #293 (line in Coconut source)


else:  #281 (line in Coconut source)
    @_coconut_tco  #281 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.Any'})  #281 (line in Coconut source)
    def _plain(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #281 (line in Coconut source)
        """What was read, with ordinary dicts and sets."""  #281 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #281 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #281 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #281 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #281 (line in Coconut source)
        if not _coconut_match_check_7:  #284 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #284 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #284 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #284 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_28, _ListedDict):  #284 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_28  #284 (line in Coconut source)
                    if not _coconut_match_kwargs:  #284 (line in Coconut source)
                        _coconut_match_check_7 = True  #284 (line in Coconut source)
            if _coconut_match_check_7:  #284 (line in Coconut source)
                x = _coconut_match_set_name_x  #284 (line in Coconut source)

                return {_plain(k): _plain(v) for k, v in x.items()}  #284 (line in Coconut source)

        if not _coconut_match_check_7:  #285 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #285 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #285 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #285 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_29, _ListedSet):  #285 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_29  #285 (line in Coconut source)
                    if not _coconut_match_kwargs:  #285 (line in Coconut source)
                        _coconut_match_check_7 = True  #285 (line in Coconut source)
            if _coconut_match_check_7:  #285 (line in Coconut source)
                x = _coconut_match_set_name_x  #285 (line in Coconut source)

                return set(map(_plain, x))  #285 (line in Coconut source)

        if not _coconut_match_check_7:  #286 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #286 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #286 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #286 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_30, list):  #286 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_30  #286 (line in Coconut source)
                    if not _coconut_match_kwargs:  #286 (line in Coconut source)
                        _coconut_match_check_7 = True  #286 (line in Coconut source)
            if _coconut_match_check_7:  #286 (line in Coconut source)
                x = _coconut_match_set_name_x  #286 (line in Coconut source)

                return [_plain(y) for y in x]  #286 (line in Coconut source)

        if not _coconut_match_check_7:  #287 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #287 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #287 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #287 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_31  #287 (line in Coconut source)
                if not _coconut_match_kwargs:  #287 (line in Coconut source)
                    _coconut_match_check_7 = True  #287 (line in Coconut source)
            if _coconut_match_check_7:  #287 (line in Coconut source)
                x = _coconut_match_set_name_x  #287 (line in Coconut source)
                if type(x) is tuple:  #287 (line in Coconut source)

                    return tuple(map(_plain, x))  #287 (line in Coconut source)
                else:  #287 (line in Coconut source)
                    _coconut_match_check_7 = False  #287 (line in Coconut source)

        if not _coconut_match_check_7:  #288 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #288 (line in Coconut source)
            if _coconut_match_args_len == 1:  #288 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], _Choice):  #288 (line in Coconut source)
                    if not _coconut_match_kwargs:  #288 (line in Coconut source)
                        _coconut_match_check_7 = True  #288 (line in Coconut source)
            if _coconut_match_check_7:  #288 (line in Coconut source)

                return _coconut_tail_call_of(_ambiguous)()  #288 (line in Coconut source)

        if not _coconut_match_check_7:  #289 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #289 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #289 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #289 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_32, tuple):  #289 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_32  #289 (line in Coconut source)
                    if not _coconut_match_kwargs:  #289 (line in Coconut source)
                        _coconut_match_check_7 = True  #289 (line in Coconut source)
            if _coconut_match_check_7:  #289 (line in Coconut source)
                x = _coconut_match_set_name_x  #289 (line in Coconut source)
                if (hasattr)(x, "_fields"):  #291 (line in Coconut source)

                    return _coconut_tail_call_of(type(x))(*map(_plain, tuple.__iter__(x)))  #292 (line in Coconut source)
                else:  #291 (line in Coconut source)
                    _coconut_match_check_7 = False  #289 (line in Coconut source)

        if not _coconut_match_check_7:  #293 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #293 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #293 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #293 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_33  #293 (line in Coconut source)
                if not _coconut_match_kwargs:  #293 (line in Coconut source)
                    _coconut_match_check_7 = True  #293 (line in Coconut source)
            if _coconut_match_check_7:  #293 (line in Coconut source)
                x = _coconut_match_set_name_x  #293 (line in Coconut source)

                return x  #293 (line in Coconut source)



        if _coconut_match_check_7 is False:  #281 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _plain', _coconut_match_args, _coconut_match_kwargs)  #281 (line in Coconut source)




if TYPE_CHECKING:  #296 (line in Coconut source)
    def _expanded(x: T.Any) -> T.List[T.Any]:  #296 (line in Coconut source)
        """Everything that something with _Choices in it could be."""  #296 (line in Coconut source)

        _coconut_case_instance_3 = _coconut.instance_of(_Choice, _coconut.typing.cast(_Choice, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #299 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_3):  #299 (line in Coconut source)
            _coconut_case_x_6 = x  #299 (line in Coconut source)
            return [y for option in _coconut_case_x_6.options for y in _expanded(option)]  #299 (line in Coconut source)
        _coconut_case_item_14 = x  #300 (line in Coconut source)
        if _coconut.bool():  #302 (line in Coconut source)
            _coconut_case_x_7 = _coconut_sentinel  #300 (line in Coconut source)
            return [_from_list(items) for items in _expanded(_coconut_case_x_7.listed)]  #302 (line in Coconut source)
        if _coconut.isinstance(x, list):  #303 (line in Coconut source)
            _coconut_case_x_8 = _coconut_sentinel  #303 (line in Coconut source)
            return list(_coconut.map(list, cartesian_product(*map(_expanded, _coconut_case_x_8))))  #303 (line in Coconut source)
        _coconut_case_x_9 = _coconut_sentinel  #304 (line in Coconut source)
        if type(_coconut_case_x_9) is tuple:  #304 (line in Coconut source)
            return list(_coconut.map(tuple, cartesian_product(*map(_expanded, _coconut_case_x_9))))  #304 (line in Coconut source)
        _coconut_case_item_15 = x  #305 (line in Coconut source)
        if _coconut.bool():  #305 (line in Coconut source)
            _coconut_case_x_10 = _coconut_sentinel  #305 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_15, tuple)  #305 (line in Coconut source)
            if (hasattr)(_coconut_case_x_10, "_fields"):  #305 (line in Coconut source)
                return [type(_coconut_case_x_10)(*ys) for ys in cartesian_product(*map(_expanded, tuple.__iter__(_coconut_case_x_10)))]  #306 (line in Coconut source)
        _coconut_case_x_11 = _coconut_sentinel  #308 (line in Coconut source)
        return [_coconut_case_x_11,]  #308 (line in Coconut source)


else:  #296 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.List[T.Any]'})  #296 (line in Coconut source)
    def _expanded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #296 (line in Coconut source)
        """Everything that something with _Choices in it could be."""  #296 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #296 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #296 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #296 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #296 (line in Coconut source)
        if not _coconut_match_check_8:  #299 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #299 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #299 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #299 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_34, _Choice):  #299 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_34  #299 (line in Coconut source)
                    if not _coconut_match_kwargs:  #299 (line in Coconut source)
                        _coconut_match_check_8 = True  #299 (line in Coconut source)
            if _coconut_match_check_8:  #299 (line in Coconut source)
                x = _coconut_match_set_name_x  #299 (line in Coconut source)

                return [y for option in x.options for y in _expanded(option)]  #299 (line in Coconut source)

        if not _coconut_match_check_8:  #300 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #300 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #300 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #300 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_35, (_ListedDict, _ListedSet)):  #300 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_35  #300 (line in Coconut source)
                    if not _coconut_match_kwargs:  #300 (line in Coconut source)
                        _coconut_match_check_8 = True  #300 (line in Coconut source)
            if _coconut_match_check_8:  #300 (line in Coconut source)
                x = _coconut_match_set_name_x  #300 (line in Coconut source)

                return [_from_list(items) for items in _expanded(x.listed)]  #302 (line in Coconut source)

        if not _coconut_match_check_8:  #303 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #303 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #303 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #303 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_36, list):  #303 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_36  #303 (line in Coconut source)
                    if not _coconut_match_kwargs:  #303 (line in Coconut source)
                        _coconut_match_check_8 = True  #303 (line in Coconut source)
            if _coconut_match_check_8:  #303 (line in Coconut source)
                x = _coconut_match_set_name_x  #303 (line in Coconut source)

                return list(_coconut.map(list, cartesian_product(*map(_expanded, x))))  #303 (line in Coconut source)

        if not _coconut_match_check_8:  #304 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #304 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #304 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #304 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_37  #304 (line in Coconut source)
                if not _coconut_match_kwargs:  #304 (line in Coconut source)
                    _coconut_match_check_8 = True  #304 (line in Coconut source)
            if _coconut_match_check_8:  #304 (line in Coconut source)
                x = _coconut_match_set_name_x  #304 (line in Coconut source)
                if type(x) is tuple:  #304 (line in Coconut source)

                    return list(_coconut.map(tuple, cartesian_product(*map(_expanded, x))))  #304 (line in Coconut source)
                else:  #304 (line in Coconut source)
                    _coconut_match_check_8 = False  #304 (line in Coconut source)

        if not _coconut_match_check_8:  #305 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #305 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #305 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #305 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_38, tuple):  #305 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_38  #305 (line in Coconut source)
                    if not _coconut_match_kwargs:  #305 (line in Coconut source)
                        _coconut_match_check_8 = True  #305 (line in Coconut source)
            if _coconut_match_check_8:  #305 (line in Coconut source)
                x = _coconut_match_set_name_x  #305 (line in Coconut source)
                if (hasattr)(x, "_fields"):  #305 (line in Coconut source)

                    return [type(x)(*ys) for ys in cartesian_product(*map(_expanded, tuple.__iter__(x)))]  #306 (line in Coconut source)
                else:  #305 (line in Coconut source)
                    _coconut_match_check_8 = False  #305 (line in Coconut source)

        if not _coconut_match_check_8:  #308 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #308 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #308 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #308 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_39  #308 (line in Coconut source)
                if not _coconut_match_kwargs:  #308 (line in Coconut source)
                    _coconut_match_check_8 = True  #308 (line in Coconut source)
            if _coconut_match_check_8:  #308 (line in Coconut source)
                x = _coconut_match_set_name_x  #308 (line in Coconut source)

                return [x,]  #308 (line in Coconut source)



        if _coconut_match_check_8 is False:  #296 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _expanded', _coconut_match_args, _coconut_match_kwargs)  #296 (line in Coconut source)




if TYPE_CHECKING:  #311 (line in Coconut source)
    def _has_choice(x: T.Any) -> bool:  #311 (line in Coconut source)
        """Whether there's a _Choice in something that was read."""  #311 (line in Coconut source)

        _coconut_case_instance_4 = _coconut.instance_of(_Choice, _coconut.typing.cast(_Choice, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #314 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_4):  #314 (line in Coconut source)
            return True  #314 (line in Coconut source)
        _coconut_case_item_16 = x  #315 (line in Coconut source)
        if _coconut.bool():  #315 (line in Coconut source)
            _coconut_case_x_12 = _coconut_sentinel  #315 (line in Coconut source)
            return any(map(_has_choice, _coconut_case_x_12.listed))  #315 (line in Coconut source)
        _coconut_case_item_17 = x  #316 (line in Coconut source)
        if _coconut.bool():  #316 (line in Coconut source)
            _coconut_case_x_13 = _coconut_sentinel  #316 (line in Coconut source)
            return any(  #316 (line in Coconut source)
                (_has_choice(y) for y in (tuple.__iter__(_coconut_case_x_13) if (_coconut.isinstance)(_coconut_case_x_13, tuple) else _coconut_case_x_13)))  #317 (line in Coconut source)
        return False  #319 (line in Coconut source)


else:  #311 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'bool'})  #311 (line in Coconut source)
    def _has_choice(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #311 (line in Coconut source)
        """Whether there's a _Choice in something that was read."""  #311 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #311 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #311 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #311 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #311 (line in Coconut source)
        if not _coconut_match_check_9:  #314 (line in Coconut source)
            if _coconut_match_args_len == 1:  #314 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], _Choice):  #314 (line in Coconut source)
                    if not _coconut_match_kwargs:  #314 (line in Coconut source)
                        _coconut_match_check_9 = True  #314 (line in Coconut source)
            if _coconut_match_check_9:  #314 (line in Coconut source)

                return True  #314 (line in Coconut source)

        if not _coconut_match_check_9:  #315 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #315 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #315 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #315 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_40, (_ListedDict, _ListedSet)):  #315 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_40  #315 (line in Coconut source)
                    if not _coconut_match_kwargs:  #315 (line in Coconut source)
                        _coconut_match_check_9 = True  #315 (line in Coconut source)
            if _coconut_match_check_9:  #315 (line in Coconut source)
                x = _coconut_match_set_name_x  #315 (line in Coconut source)

                return any(map(_has_choice, x.listed))  #315 (line in Coconut source)

        if not _coconut_match_check_9:  #316 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #316 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #316 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #316 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_41, (list, tuple)):  #316 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_41  #316 (line in Coconut source)
                    if not _coconut_match_kwargs:  #316 (line in Coconut source)
                        _coconut_match_check_9 = True  #316 (line in Coconut source)
            if _coconut_match_check_9:  #316 (line in Coconut source)
                x = _coconut_match_set_name_x  #316 (line in Coconut source)

                return any(  #316 (line in Coconut source)
                    (_has_choice(y) for y in (tuple.__iter__(x) if (_coconut.isinstance)(x, tuple) else x)))  #317 (line in Coconut source)

        if not _coconut_match_check_9:  #319 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #319 (line in Coconut source)
            if _coconut_match_args_len == 1:  #319 (line in Coconut source)
                if not _coconut_match_kwargs:  #319 (line in Coconut source)
                    _coconut_match_check_9 = True  #319 (line in Coconut source)
            if _coconut_match_check_9:  #319 (line in Coconut source)

                return False  #319 (line in Coconut source)



        if _coconut_match_check_9 is False:  #311 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _has_choice', _coconut_match_args, _coconut_match_kwargs)  #311 (line in Coconut source)




if TYPE_CHECKING:  #322 (line in Coconut source)
    @_coconut_tco  #322 (line in Coconut source)
    def _read_items(close: str, states: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], str])], done: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]:  #322 (line in Coconut source)
        """
    Read the rest of comma-separated sequences up to close: states holds the
    partial parses (items so far, rest of the input), and done the complete
    ones. Tail-recursive, so long lists don't overflow the stack.
    """  #322 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((states,)))  #333 (line in Coconut source)
        if _coconut.isinstance(states, _coconut.abc.Sequence) and not _coconut.isinstance(states, (_coconut.str, _coconut.bytes)) and _coconut.len(states) == 0:  #333 (line in Coconut source)
            return done  #333 (line in Coconut source)
        return _read_items(  #334 (line in Coconut source)
            close, [  #335 (line in Coconut source)
                (acc + (x,), u)  #337 (line in Coconut source)
                for acc, t in states  #338 (line in Coconut source)
                for v in _after([",",], t)  #339 (line in Coconut source)
                for x, u in _reads_prec(0, v)],  #340 (line in Coconut source)
            list(done) + [  #342 (line in Coconut source)
                (list(acc), end) for acc, t in states for end in _after([close,], t)])  #343 (line in Coconut source)


else:  #322 (line in Coconut source)
    @_coconut_tco  #322 (line in Coconut source)
    @_coconut_match_params('0 close, states, done', {"close": 'str', "states": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], str])]', "done": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]'})  #322 (line in Coconut source)
    def _read_items(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #322 (line in Coconut source)
        """
    Read the rest of comma-separated sequences up to close: states holds the
    partial parses (items so far, rest of the input), and done the complete
    ones. Tail-recursive, so long lists don't overflow the stack.
    """  #322 (line in Coconut source)
        def _coconut_mock_2(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #322 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #322 (line in Coconut source)
        while True:  #322 (line in Coconut source)

            _coconut_match_check_10 = False  # type: _coconut.bool  #322 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #322 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #322 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #322 (line in Coconut source)
            if not _coconut_match_check_10:  #333 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #333 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #333 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_args[1]  #333 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #333 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_42, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_42, _coconut.list) or _coconut.isinstance(_coconut_match_temp_42, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_42, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_42) == 0):  #333 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_43  #333 (line in Coconut source)
                        if not _coconut_match_kwargs:  #333 (line in Coconut source)
                            _coconut_match_check_10 = True  #333 (line in Coconut source)
                if _coconut_match_check_10:  #333 (line in Coconut source)
                    done = _coconut_match_set_name_done  #333 (line in Coconut source)
                    if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_42, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_42, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_42, _coconut.str_like_types)):  #333 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [], done)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #333 (line in Coconut source)

                    return done  #333 (line in Coconut source)

            if not _coconut_match_check_10:  #334 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #334 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("close" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("states" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #334 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("close")  #334 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("states")  #334 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #334 (line in Coconut source)
                    _coconut_match_set_name_close = _coconut_match_temp_44  #334 (line in Coconut source)
                    _coconut_match_set_name_states = _coconut_match_temp_45  #334 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_temp_46  #334 (line in Coconut source)
                    if not _coconut_match_kwargs:  #334 (line in Coconut source)
                        _coconut_match_check_10 = True  #334 (line in Coconut source)
                if _coconut_match_check_10:  #334 (line in Coconut source)
                    close = _coconut_match_set_name_close  #334 (line in Coconut source)
                    states = _coconut_match_set_name_states  #334 (line in Coconut source)
                    done = _coconut_match_set_name_done  #334 (line in Coconut source)

                    try:  #334 (line in Coconut source)
                        _coconut_tre_check_0 = _read_items is _coconut_recursive_func_2  #334 (line in Coconut source)
                    except _coconut.NameError:  #334 (line in Coconut source)
                        _coconut_tre_check_0 = False  #334 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #334 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_2(close, [  #334 (line in Coconut source)
                                (acc + (x,), u)  #337 (line in Coconut source)
                                for acc, t in states  #338 (line in Coconut source)
                                for v in _after([",",], t)  #339 (line in Coconut source)
                                for x, u in _reads_prec(0, v)],  #340 (line in Coconut source)
                            list(done) + [  #342 (line in Coconut source)
                                (list(acc), end) for acc, t in states for end in _after([close,], t)])  #343 (line in Coconut source)
                        continue  #334 (line in Coconut source)
                    else:  #334 (line in Coconut source)
                        return _coconut_tail_call_of(_read_items)(  #334 (line in Coconut source)
                            close, [  #335 (line in Coconut source)
                                (acc + (x,), u)  #337 (line in Coconut source)
                                for acc, t in states  #338 (line in Coconut source)
                                for v in _after([",",], t)  #339 (line in Coconut source)
                                for x, u in _reads_prec(0, v)],  #340 (line in Coconut source)
                            list(done) + [  #342 (line in Coconut source)
                                (list(acc), end) for acc, t in states for end in _after([close,], t)])  #343 (line in Coconut source)




            if _coconut_match_check_10 is False:  #322 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _read_items', _coconut_match_args, _coconut_match_kwargs)  #322 (line in Coconut source)
            return None  #322 (line in Coconut source)

    _coconut_recursive_func_2 = _read_items  #322 (line in Coconut source)



@_coconut_tco  #348 (line in Coconut source)
def _read_sequence(close: str, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]:  #348 (line in Coconut source)
    """Read a comma-separated sequence up to close (after the opening bracket)."""  #349 (line in Coconut source)
    if TYPE_CHECKING:  #350 (line in Coconut source)
        return [([], end) for end in _after([close,], s)] or _read_items(  #350 (line in Coconut source)
            close, [((x,), t) for x, t in _reads_prec(0, s)], [])  #351 (line in Coconut source)
    else:  #350 (line in Coconut source)
        _coconut_tail_operand_0 = [([], end) for end in _after([close,], s)]  #350 (line in Coconut source)
        if _coconut_tail_operand_0:  #350 (line in Coconut source)
            return _coconut_tail_operand_0  #350 (line in Coconut source)
        return _coconut_tail_call_of(_read_items)(  #350 (line in Coconut source)
            close, [((x,), t) for x, t in _reads_prec(0, s)], [])  #351 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_sequence)  #348 (line in Coconut source)


if TYPE_CHECKING:  #355 (line in Coconut source)
    def _read_constructor_args(con: T.Any, acc: T.Tuple[T.Any, ...], s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #355 (line in Coconut source)
        """Read the rest of a constructor's arguments (after the ones in acc)."""  #355 (line in Coconut source)

        _coconut_case_con_0 = con  #358 (line in Coconut source)
        if len(acc) == len(_coconut_case_con_0._fields):  #358 (line in Coconut source)
            return [(_coconut_case_con_0(*acc), s),]  #358 (line in Coconut source)
        return [  #359 (line in Coconut source)
            r  #360 (line in Coconut source)
            for x, t in _reads_prec(11, s)  #361 (line in Coconut source)
            for r in _read_constructor_args(con, acc + (x,), t)]  #362 (line in Coconut source)


else:  #355 (line in Coconut source)
    @_coconut_match_params('0 con, acc, s', {"con": 'T.Any', "acc": 'T.Tuple[T.Any, ...]', "s": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #355 (line in Coconut source)
    def _read_constructor_args(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #355 (line in Coconut source)
        """Read the rest of a constructor's arguments (after the ones in acc)."""  #355 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #355 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #355 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #355 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #355 (line in Coconut source)
        if not _coconut_match_check_11:  #358 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #358 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #358 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("con")  #358 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("acc")  #358 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #358 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_47  #358 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_48  #358 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_49  #358 (line in Coconut source)
                if not _coconut_match_kwargs:  #358 (line in Coconut source)
                    _coconut_match_check_11 = True  #358 (line in Coconut source)
            if _coconut_match_check_11:  #358 (line in Coconut source)
                con = _coconut_match_set_name_con  #358 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #358 (line in Coconut source)
                s = _coconut_match_set_name_s  #358 (line in Coconut source)
                if len(acc) == len(con._fields):  #358 (line in Coconut source)

                    return [(con(*acc), s),]  #358 (line in Coconut source)
                else:  #358 (line in Coconut source)
                    _coconut_match_check_11 = False  #358 (line in Coconut source)

        if not _coconut_match_check_11:  #359 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #359 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #359 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("con")  #359 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("acc")  #359 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #359 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_50  #359 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_51  #359 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_52  #359 (line in Coconut source)
                if not _coconut_match_kwargs:  #359 (line in Coconut source)
                    _coconut_match_check_11 = True  #359 (line in Coconut source)
            if _coconut_match_check_11:  #359 (line in Coconut source)
                con = _coconut_match_set_name_con  #359 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #359 (line in Coconut source)
                s = _coconut_match_set_name_s  #359 (line in Coconut source)

                return [r  #360 (line in Coconut source)
                    for x, t in _reads_prec(11, s)  #361 (line in Coconut source)
                    for r in _read_constructor_args(con, acc + (x,), t)]  #362 (line in Coconut source)



        if _coconut_match_check_11 is False:  #355 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_constructor_args', _coconut_match_args, _coconut_match_kwargs)  #355 (line in Coconut source)




if TYPE_CHECKING:  #366 (line in Coconut source)
    def _read_record(con: T.Any, acc: T.Tuple[T.Any, ...], s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #366 (line in Coconut source)
        """Read the rest of the {field = value, ...} part of record syntax (after the fields in acc)."""  #366 (line in Coconut source)

        _coconut_case_con_1 = con  #369 (line in Coconut source)
        if len(acc) == len(_coconut_case_con_1._fields):  #373 (line in Coconut source)
            return [(_coconut_case_con_1(*acc), t) for t in _after(["}",], s)]  #374 (line in Coconut source)
        _coconut_case_con_2 = _coconut_sentinel  #375 (line in Coconut source)
        return [  #375 (line in Coconut source)
            r  #376 (line in Coconut source)
            for t in _after(["," if acc else "{", _coconut_case_con_2._fields[len(acc)], "="], s)  #377 (line in Coconut source)
            for x, u in _reads_prec(0, t)  #378 (line in Coconut source)
            for r in _read_record(_coconut_case_con_2, acc + (x,), u)]  #379 (line in Coconut source)


else:  #366 (line in Coconut source)
    @_coconut_match_params('0 con, acc, s', {"con": 'T.Any', "acc": 'T.Tuple[T.Any, ...]', "s": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #366 (line in Coconut source)
    def _read_record(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #366 (line in Coconut source)
        """Read the rest of the {field = value, ...} part of record syntax (after the fields in acc)."""  #366 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #366 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #366 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #366 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #366 (line in Coconut source)
        if not _coconut_match_check_12:  #369 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #369 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #369 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("con")  #369 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("acc")  #369 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #369 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_53  #369 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_54  #369 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_55  #369 (line in Coconut source)
                if not _coconut_match_kwargs:  #369 (line in Coconut source)
                    _coconut_match_check_12 = True  #369 (line in Coconut source)
            if _coconut_match_check_12:  #369 (line in Coconut source)
                con = _coconut_match_set_name_con  #369 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #369 (line in Coconut source)
                s = _coconut_match_set_name_s  #369 (line in Coconut source)
                if len(acc) == len(con._fields):  #373 (line in Coconut source)

                    return [(con(*acc), t) for t in _after(["}",], s)]  #374 (line in Coconut source)
                else:  #373 (line in Coconut source)
                    _coconut_match_check_12 = False  #369 (line in Coconut source)

        if not _coconut_match_check_12:  #375 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #375 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #375 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("con")  #375 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("acc")  #375 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #375 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_56  #375 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_57  #375 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_58  #375 (line in Coconut source)
                if not _coconut_match_kwargs:  #375 (line in Coconut source)
                    _coconut_match_check_12 = True  #375 (line in Coconut source)
            if _coconut_match_check_12:  #375 (line in Coconut source)
                con = _coconut_match_set_name_con  #375 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #375 (line in Coconut source)
                s = _coconut_match_set_name_s  #375 (line in Coconut source)

                return [r  #376 (line in Coconut source)
                    for t in _after(["," if acc else "{", con._fields[len(acc)], "="], s)  #377 (line in Coconut source)
                    for x, u in _reads_prec(0, t)  #378 (line in Coconut source)
                    for r in _read_record(con, acc + (x,), u)]  #379 (line in Coconut source)



        if _coconut_match_check_12 is False:  #366 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_record', _coconut_match_args, _coconut_match_kwargs)  #366 (line in Coconut source)




if TYPE_CHECKING:  #383 (line in Coconut source)
    @_coconut_tco  #383 (line in Coconut source)
    def _read_constructor(d: int, con: T.Any, rest: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #383 (line in Coconut source)

        _coconut_case_con_3 = con  #385 (line in Coconut source)
        if not _coconut_case_con_3._fields:  #385 (line in Coconut source)
            return [(_coconut_case_con_3(), rest),]  #385 (line in Coconut source)
        _coconut_case_con_4 = con  #386 (line in Coconut source)
        if getattr(_coconut_case_con_4, "__record_syntax__", False) and d <= 11:  #390 (line in Coconut source)
            return _read_record(_coconut_case_con_4, (), rest)  #391 (line in Coconut source)
        _coconut_case_con_5 = _coconut_sentinel  #392 (line in Coconut source)
        if d <= 10:  #392 (line in Coconut source)
            return _read_constructor_args(_coconut_case_con_5, (), rest)  #392 (line in Coconut source)
        return []  #393 (line in Coconut source)


else:  #383 (line in Coconut source)
    @_coconut_tco  #383 (line in Coconut source)
    @_coconut_match_params('0 d, con, rest', {"d": 'int', "con": 'T.Any', "rest": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #383 (line in Coconut source)
    def _read_constructor(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #383 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #383 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #383 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #383 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #383 (line in Coconut source)
        if not _coconut_match_check_13:  #385 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #385 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #385 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("con")  #385 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #385 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_59  #385 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_60  #385 (line in Coconut source)
                if not _coconut_match_kwargs:  #385 (line in Coconut source)
                    _coconut_match_check_13 = True  #385 (line in Coconut source)
            if _coconut_match_check_13:  #385 (line in Coconut source)
                con = _coconut_match_set_name_con  #385 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #385 (line in Coconut source)
                if not con._fields:  #385 (line in Coconut source)

                    return [(con(), rest),]  #385 (line in Coconut source)
                else:  #385 (line in Coconut source)
                    _coconut_match_check_13 = False  #385 (line in Coconut source)

        if not _coconut_match_check_13:  #386 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #386 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #386 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #386 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("con")  #386 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #386 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_61  #386 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_62  #386 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_63  #386 (line in Coconut source)
                if not _coconut_match_kwargs:  #386 (line in Coconut source)
                    _coconut_match_check_13 = True  #386 (line in Coconut source)
            if _coconut_match_check_13:  #386 (line in Coconut source)
                d = _coconut_match_set_name_d  #386 (line in Coconut source)
                con = _coconut_match_set_name_con  #386 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #386 (line in Coconut source)
                if getattr(con, "__record_syntax__", False) and d <= 11:  #390 (line in Coconut source)

                    return _coconut_tail_call_of(_read_record)(con, (), rest)  #391 (line in Coconut source)
                else:  #390 (line in Coconut source)
                    _coconut_match_check_13 = False  #386 (line in Coconut source)

        if not _coconut_match_check_13:  #392 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #392 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #392 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #392 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("con")  #392 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #392 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_64  #392 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_65  #392 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_66  #392 (line in Coconut source)
                if not _coconut_match_kwargs:  #392 (line in Coconut source)
                    _coconut_match_check_13 = True  #392 (line in Coconut source)
            if _coconut_match_check_13:  #392 (line in Coconut source)
                d = _coconut_match_set_name_d  #392 (line in Coconut source)
                con = _coconut_match_set_name_con  #392 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #392 (line in Coconut source)
                if d <= 10:  #392 (line in Coconut source)

                    return _coconut_tail_call_of(_read_constructor_args)(con, (), rest)  #392 (line in Coconut source)
                else:  #392 (line in Coconut source)
                    _coconut_match_check_13 = False  #392 (line in Coconut source)

        if not _coconut_match_check_13:  #393 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #393 (line in Coconut source)
            if _coconut_match_args_len == 3:  #393 (line in Coconut source)
                if not _coconut_match_kwargs:  #393 (line in Coconut source)
                    _coconut_match_check_13 = True  #393 (line in Coconut source)
            if _coconut_match_check_13:  #393 (line in Coconut source)

                return []  #393 (line in Coconut source)



        if _coconut_match_check_13 is False:  #383 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_constructor', _coconut_match_args, _coconut_match_kwargs)  #383 (line in Coconut source)




if TYPE_CHECKING:  #396 (line in Coconut source)
    @_coconut_tco  #396 (line in Coconut source)
    def _read_token(d: int, token: str, rest: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #396 (line in Coconut source)
        """Read the value that starts with token (with rest after it) at precedence d."""  #396 (line in Coconut source)

        if token == "":  #399 (line in Coconut source)
            return []  #399 (line in Coconut source)
        if token == "(":  #400 (line in Coconut source)
            return [(items[0] if len(items) == 1 else tuple(items), t)  #401 (line in Coconut source)
                for items, t in _read_sequence(")", rest)]  #402 (line in Coconut source)
        if token == "[":  #404 (line in Coconut source)
            return _read_sequence("]", rest)  #404 (line in Coconut source)
        if token[0].isdigit():  #405 (line in Coconut source)
            return [(_read_number_token(token), rest),]  #405 (line in Coconut source)
        if token == "-":  #406 (line in Coconut source)
            if d <= 6:  #406 (line in Coconut source)
                return [(-x, t) for x, t in _read_atom(7, rest) if (isinstance)(x, (int, float, _Fraction))]  #407 (line in Coconut source)
        _coconut_case_item_18 = token  #409 (line in Coconut source)
        if _coconut.bool():  #409 (line in Coconut source)
            _coconut_case_body_0 = _coconut_sentinel  #409 (line in Coconut source)
            return [(val, rest) for val, _ in _read_string_body((), _coconut_case_body_0)]  #409 (line in Coconut source)
        _coconut_case_item_19 = token  #410 (line in Coconut source)
        if _coconut.bool():  #410 (line in Coconut source)
            _coconut_case_body_1 = _coconut_sentinel  #410 (line in Coconut source)
            return [(c, rest) for c, _ in readLitChar(_coconut_case_body_1[:-1])]  #410 (line in Coconut source)
        if (token == "True" or token == "False"):  #411 (line in Coconut source)
            _coconut_case_token_0 = token  #411 (line in Coconut source)
            return [(_coconut_case_token_0 == "True", rest),]  #411 (line in Coconut source)
        if token == "fromList":  #412 (line in Coconut source)
            if d <= 10:  #412 (line in Coconut source)
                return [(_from_list(items), t)  #413 (line in Coconut source)
                    for items, t in _reads_prec(11, rest)  #414 (line in Coconut source)
                    if (_coconut.isinstance)(items, list)]  #415 (line in Coconut source)
        # (how a tuple of one element is shown)
        if token == "MkSolo":  #418 (line in Coconut source)
            if d <= 10:  #418 (line in Coconut source)
                return [((x,), t) for x, t in _reads_prec(11, rest)]  #418 (line in Coconut source)
        if (token == "NaN" or  #419 (line in Coconut source)
            token == "Infinity"):  #420 (line in Coconut source)
            _coconut_case_token_1 = token  #420 (line in Coconut source)
            return [(float(_coconut_case_token_1.lower().replace("infinity", "inf")), rest),]  #420 (line in Coconut source)
        return next(filter(bool, (  #422 (line in Coconut source)
            _chosen([r for con in cons for r in _read_constructor(d, con, rest)])  #423 (line in Coconut source)
            for cons in _constructors_named(token))), [])  #424 (line in Coconut source)


else:  #396 (line in Coconut source)
    @_coconut_tco  #396 (line in Coconut source)
    @_coconut_match_params('0 d, token, rest', {"d": 'int', "token": 'str', "rest": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #396 (line in Coconut source)
    def _read_token(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #396 (line in Coconut source)
        """Read the value that starts with token (with rest after it) at precedence d."""  #396 (line in Coconut source)

        _coconut_match_check_14 = False  # type: _coconut.bool  #396 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #396 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #396 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #396 (line in Coconut source)
        if not _coconut_match_check_14:  #399 (line in Coconut source)
            if _coconut_match_args_len == 3:  #399 (line in Coconut source)
                if _coconut_match_args[1] == "":  #399 (line in Coconut source)
                    if not _coconut_match_kwargs:  #399 (line in Coconut source)
                        _coconut_match_check_14 = True  #399 (line in Coconut source)
            if _coconut_match_check_14:  #399 (line in Coconut source)

                return []  #399 (line in Coconut source)

        if not _coconut_match_check_14:  #400 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #400 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #400 (line in Coconut source)
                if _coconut_match_args[1] == "(":  #400 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #400 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_67  #400 (line in Coconut source)
                    if not _coconut_match_kwargs:  #400 (line in Coconut source)
                        _coconut_match_check_14 = True  #400 (line in Coconut source)
            if _coconut_match_check_14:  #400 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #400 (line in Coconut source)

                return [(items[0] if len(items) == 1 else tuple(items), t)  #401 (line in Coconut source)
                    for items, t in _read_sequence(")", rest)]  #402 (line in Coconut source)

        if not _coconut_match_check_14:  #404 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #404 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #404 (line in Coconut source)
                if _coconut_match_args[1] == "[":  #404 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #404 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_68  #404 (line in Coconut source)
                    if not _coconut_match_kwargs:  #404 (line in Coconut source)
                        _coconut_match_check_14 = True  #404 (line in Coconut source)
            if _coconut_match_check_14:  #404 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #404 (line in Coconut source)

                return _coconut_tail_call_of(_read_sequence)("]", rest)  #404 (line in Coconut source)

        if not _coconut_match_check_14:  #405 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #405 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("token" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #405 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("token")  #405 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #405 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_69  #405 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_70  #405 (line in Coconut source)
                if not _coconut_match_kwargs:  #405 (line in Coconut source)
                    _coconut_match_check_14 = True  #405 (line in Coconut source)
            if _coconut_match_check_14:  #405 (line in Coconut source)
                token = _coconut_match_set_name_token  #405 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #405 (line in Coconut source)
                if token[0].isdigit():  #405 (line in Coconut source)

                    return [(_read_number_token(token), rest),]  #405 (line in Coconut source)
                else:  #405 (line in Coconut source)
                    _coconut_match_check_14 = False  #405 (line in Coconut source)

        if not _coconut_match_check_14:  #406 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #406 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("d" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #406 (line in Coconut source)
                if _coconut_match_args[1] == "-":  #406 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #406 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #406 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_71  #406 (line in Coconut source)
                    if not _coconut_match_kwargs:  #406 (line in Coconut source)
                        _coconut_match_check_14 = True  #406 (line in Coconut source)
            if _coconut_match_check_14:  #406 (line in Coconut source)
                d = _coconut_match_set_name_d  #406 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #406 (line in Coconut source)
                if d <= 6:  #406 (line in Coconut source)

                    return [(-x, t) for x, t in _read_atom(7, rest) if (isinstance)(x, (int, float, _Fraction))]  #407 (line in Coconut source)
                else:  #406 (line in Coconut source)
                    _coconut_match_check_14 = False  #406 (line in Coconut source)

        if not _coconut_match_check_14:  #409 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #409 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #409 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith('"')):  #409 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #409 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_args[1][1:]  #409 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_72  #409 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_73  #409 (line in Coconut source)
                    if not _coconut_match_kwargs:  #409 (line in Coconut source)
                        _coconut_match_check_14 = True  #409 (line in Coconut source)
            if _coconut_match_check_14:  #409 (line in Coconut source)
                body = _coconut_match_set_name_body  #409 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #409 (line in Coconut source)

                return [(val, rest) for val, _ in _read_string_body((), body)]  #409 (line in Coconut source)

        if not _coconut_match_check_14:  #410 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #410 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #410 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith("'")):  #410 (line in Coconut source)
                    _coconut_match_temp_74 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #410 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_args[1][1:]  #410 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_74  #410 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_75  #410 (line in Coconut source)
                    if not _coconut_match_kwargs:  #410 (line in Coconut source)
                        _coconut_match_check_14 = True  #410 (line in Coconut source)
            if _coconut_match_check_14:  #410 (line in Coconut source)
                body = _coconut_match_set_name_body  #410 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #410 (line in Coconut source)

                return [(c, rest) for c, _ in readLitChar(body[:-1])]  #410 (line in Coconut source)

        if not _coconut_match_check_14:  #411 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #411 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("token" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #411 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("token")  #411 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #411 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_76  #411 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_77  #411 (line in Coconut source)
                if not _coconut_match_kwargs:  #411 (line in Coconut source)
                    _coconut_match_check_14 = True  #411 (line in Coconut source)
            if _coconut_match_check_14:  #411 (line in Coconut source)
                _coconut_match_check_14 = False  #411 (line in Coconut source)
                if not _coconut_match_check_14:  #411 (line in Coconut source)
                    if _coconut_match_temp_76 == "True":  #411 (line in Coconut source)
                        _coconut_match_check_14 = True  #411 (line in Coconut source)

                if not _coconut_match_check_14:  #411 (line in Coconut source)
                    if _coconut_match_temp_76 == "False":  #411 (line in Coconut source)
                        _coconut_match_check_14 = True  #411 (line in Coconut source)

            if _coconut_match_check_14:  #411 (line in Coconut source)
                token = _coconut_match_set_name_token  #411 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #411 (line in Coconut source)

                return [(token == "True", rest),]  #411 (line in Coconut source)

        if not _coconut_match_check_14:  #412 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #412 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("d" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #412 (line in Coconut source)
                if _coconut_match_args[1] == "fromList":  #412 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #412 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #412 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_78  #412 (line in Coconut source)
                    if not _coconut_match_kwargs:  #412 (line in Coconut source)
                        _coconut_match_check_14 = True  #412 (line in Coconut source)
            if _coconut_match_check_14:  #412 (line in Coconut source)
                d = _coconut_match_set_name_d  #412 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #412 (line in Coconut source)
                if d <= 10:  #412 (line in Coconut source)

                    return [(_from_list(items), t)  #413 (line in Coconut source)
                        for items, t in _reads_prec(11, rest)  #414 (line in Coconut source)
                        if (_coconut.isinstance)(items, list)]  #415 (line in Coconut source)

                else:  #412 (line in Coconut source)
                    _coconut_match_check_14 = False  #412 (line in Coconut source)

        if not _coconut_match_check_14:  #418 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #418 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("d" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #418 (line in Coconut source)
                if _coconut_match_args[1] == "MkSolo":  #418 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #418 (line in Coconut source)
                    _coconut_match_temp_79 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #418 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_79  #418 (line in Coconut source)
                    if not _coconut_match_kwargs:  #418 (line in Coconut source)
                        _coconut_match_check_14 = True  #418 (line in Coconut source)
            if _coconut_match_check_14:  #418 (line in Coconut source)
                d = _coconut_match_set_name_d  #418 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #418 (line in Coconut source)
                if d <= 10:  #418 (line in Coconut source)

                    return [((x,), t) for x, t in _reads_prec(11, rest)]  #418 (line in Coconut source)
                else:  #418 (line in Coconut source)
                    _coconut_match_check_14 = False  #418 (line in Coconut source)

        if not _coconut_match_check_14:  #419 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #419 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("token" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #419 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("token")  #419 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #419 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_80  #419 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_81  #419 (line in Coconut source)
                if not _coconut_match_kwargs:  #419 (line in Coconut source)
                    _coconut_match_check_14 = True  #419 (line in Coconut source)
            if _coconut_match_check_14:  #419 (line in Coconut source)
                _coconut_match_check_14 = False  #419 (line in Coconut source)
                if not _coconut_match_check_14:  #419 (line in Coconut source)
                    if _coconut_match_temp_80 == "NaN":  #419 (line in Coconut source)
                        _coconut_match_check_14 = True  #419 (line in Coconut source)

                if not _coconut_match_check_14:  #419 (line in Coconut source)
                    if _coconut_match_temp_80 == "Infinity":  #419 (line in Coconut source)
                        _coconut_match_check_14 = True  #419 (line in Coconut source)

            if _coconut_match_check_14:  #419 (line in Coconut source)
                token = _coconut_match_set_name_token  #419 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #419 (line in Coconut source)

                return [(float(token.lower().replace("infinity", "inf")), rest),]  #420 (line in Coconut source)

        if not _coconut_match_check_14:  #422 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #422 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("token" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #422 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #422 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("token")  #422 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #422 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_82  #422 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_83  #422 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_84  #422 (line in Coconut source)
                if not _coconut_match_kwargs:  #422 (line in Coconut source)
                    _coconut_match_check_14 = True  #422 (line in Coconut source)
            if _coconut_match_check_14:  #422 (line in Coconut source)
                d = _coconut_match_set_name_d  #422 (line in Coconut source)
                token = _coconut_match_set_name_token  #422 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #422 (line in Coconut source)

                return next(filter(bool, (  #422 (line in Coconut source)
                    _chosen([r for con in cons for r in _read_constructor(d, con, rest)])  #423 (line in Coconut source)
                    for cons in _constructors_named(token))), [])  #424 (line in Coconut source)



        if _coconut_match_check_14 is False:  #396 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_token', _coconut_match_args, _coconut_match_kwargs)  #396 (line in Coconut source)




def _read_atom(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #428 (line in Coconut source)
    return [r for token, rest in lex(s) for r in _read_token(d, token, rest)]  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_atom)  #428 (line in Coconut source)


if TYPE_CHECKING:  #432 (line in Coconut source)
    def _read_operators(d: int, x: T.Any, t: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #432 (line in Coconut source)
        """Read any operators (%, :+, and infix constructors) that follow x."""  #432 (line in Coconut source)

        _coconut_case_item_20 = x  #435 (line in Coconut source)
        if _coconut.bool():  #435 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_20, int)  #435 (line in Coconut source)
            _coconut_case_x_14 = _coconut_case_item_20  #435 (line in Coconut source)
            if d <= 7 and _after(["%",], t):  #435 (line in Coconut source)
                return [(_Fraction(_coconut_case_x_14, y), v)  #436 (line in Coconut source)
                    for u in _after(["%",], t)  #437 (line in Coconut source)
                    for y, v in _read_atom(8, u)  #438 (line in Coconut source)
                    if (_coconut.isinstance)(y, int)]  #439 (line in Coconut source)
        _coconut_case_item_21 = x  #441 (line in Coconut source)
        if _coconut.bool():  #441 (line in Coconut source)
            _coconut_case_x_15 = _coconut_sentinel  #441 (line in Coconut source)
            if d <= 6 and _after([":+",], t):  #441 (line in Coconut source)
                return [(complex(_coconut_case_x_15, y), v)  #442 (line in Coconut source)
                    for u in _after([":+",], t)  #443 (line in Coconut source)
                    for y, v in _reads_prec(7, u)  #444 (line in Coconut source)
                    if (_coconut.isinstance)(y, (int, float))]  #445 (line in Coconut source)
        _coconut_case_x_16 = _coconut_sentinel  #447 (line in Coconut source)
        return (next)((  #447 (line in Coconut source)
            [(con(_coconut_case_x_16, y), v) for u in after_op for y, v in _reads_prec(prec + 1, u)]  #448 (line in Coconut source)
            for op, (prec, con) in readable_infix_constructors.items()  #449 (line in Coconut source)
            if d <= prec  #450 (line in Coconut source)
            for after_op in (_after([op,], t),)  #451 (line in Coconut source)
            if after_op), [(_coconut_case_x_16, t),])  #452 (line in Coconut source)


else:  #432 (line in Coconut source)
    @_coconut_match_params('0 d, x, t', {"d": 'int', "x": 'T.Any', "t": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #432 (line in Coconut source)
    def _read_operators(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #432 (line in Coconut source)
        """Read any operators (%, :+, and infix constructors) that follow x."""  #432 (line in Coconut source)

        _coconut_match_check_15 = False  # type: _coconut.bool  #432 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #432 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #432 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #432 (line in Coconut source)
        if not _coconut_match_check_15:  #435 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #435 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("t" in _coconut_match_kwargs)):  #435 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #435 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #435 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t")  #435 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_85  #435 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_87  #435 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_86, int):  #435 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_86  #435 (line in Coconut source)
                    if not _coconut_match_kwargs:  #435 (line in Coconut source)
                        _coconut_match_check_15 = True  #435 (line in Coconut source)
            if _coconut_match_check_15:  #435 (line in Coconut source)
                d = _coconut_match_set_name_d  #435 (line in Coconut source)
                x = _coconut_match_set_name_x  #435 (line in Coconut source)
                t = _coconut_match_set_name_t  #435 (line in Coconut source)
                if d <= 7 and _after(["%",], t):  #435 (line in Coconut source)

                    return [(_Fraction(x, y), v)  #436 (line in Coconut source)
                        for u in _after(["%",], t)  #437 (line in Coconut source)
                        for y, v in _read_atom(8, u)  #438 (line in Coconut source)
                        if (_coconut.isinstance)(y, int)]  #439 (line in Coconut source)
                else:  #435 (line in Coconut source)
                    _coconut_match_check_15 = False  #435 (line in Coconut source)

        if not _coconut_match_check_15:  #441 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #441 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("t" in _coconut_match_kwargs)):  #441 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #441 (line in Coconut source)
                _coconut_match_temp_89 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #441 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t")  #441 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_88  #441 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_90  #441 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_89, (int, float)):  #441 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_89  #441 (line in Coconut source)
                    if not _coconut_match_kwargs:  #441 (line in Coconut source)
                        _coconut_match_check_15 = True  #441 (line in Coconut source)
            if _coconut_match_check_15:  #441 (line in Coconut source)
                d = _coconut_match_set_name_d  #441 (line in Coconut source)
                x = _coconut_match_set_name_x  #441 (line in Coconut source)
                t = _coconut_match_set_name_t  #441 (line in Coconut source)
                if d <= 6 and _after([":+",], t):  #441 (line in Coconut source)

                    return [(complex(x, y), v)  #442 (line in Coconut source)
                        for u in _after([":+",], t)  #443 (line in Coconut source)
                        for y, v in _reads_prec(7, u)  #444 (line in Coconut source)
                        if (_coconut.isinstance)(y, (int, float))]  #445 (line in Coconut source)
                else:  #441 (line in Coconut source)
                    _coconut_match_check_15 = False  #441 (line in Coconut source)

        if not _coconut_match_check_15:  #447 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #447 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("t" in _coconut_match_kwargs)):  #447 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #447 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #447 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t")  #447 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_91  #447 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_92  #447 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_93  #447 (line in Coconut source)
                if not _coconut_match_kwargs:  #447 (line in Coconut source)
                    _coconut_match_check_15 = True  #447 (line in Coconut source)
            if _coconut_match_check_15:  #447 (line in Coconut source)
                d = _coconut_match_set_name_d  #447 (line in Coconut source)
                x = _coconut_match_set_name_x  #447 (line in Coconut source)
                t = _coconut_match_set_name_t  #447 (line in Coconut source)

                return (next)((  #453 (line in Coconut source)
                    [(con(x, y), v) for u in after_op for y, v in _reads_prec(prec + 1, u)]  #448 (line in Coconut source)
                    for op, (prec, con) in readable_infix_constructors.items()  #449 (line in Coconut source)
                    if d <= prec  #450 (line in Coconut source)
                    for after_op in (_after([op,], t),)  #451 (line in Coconut source)
                    if after_op), [(x, t),])  #452 (line in Coconut source)



        if _coconut_match_check_15 is False:  #432 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_operators', _coconut_match_args, _coconut_match_kwargs)  #432 (line in Coconut source)




def _reads_prec(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #456 (line in Coconut source)
    """readsPrec, whose dicts and sets still know the lists that they were read from."""  #457 (line in Coconut source)
    return [r for x, t in _read_atom(d, s) for r in _read_operators(d, x, t)]  #458 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reads_prec)  #456 (line in Coconut source)


def readsPrec(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #461 (line in Coconut source)
    """
    readsPrec :: Read a => Int -> ReadS a
    -- d is the operator precedence of the enclosing context (0-11)
    """  #465 (line in Coconut source)
    return [  #466 (line in Coconut source)
        (_plain(y) if "fromList" in s else y, t)  #467 (line in Coconut source)
        for x, t in _reads_prec(d, s)  #468 (line in Coconut source)
        for y in (_expanded(x) if _has_choice(x) else (x,))]  #469 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readsPrec)  #461 (line in Coconut source)


@_coconut_tco  #473 (line in Coconut source)
def reads(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #473 (line in Coconut source)
    """
    reads :: Read a => ReadS a
    """  #476 (line in Coconut source)
    return _coconut_tail_call_of(readsPrec)(0, s)  #477 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reads)  #473 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #480 (line in Coconut source)

def readParen(mandatory: bool, g: ReadS[_coconut_typevar_A_1]) -> ReadS[_coconut_typevar_A_1]:  #480 (line in Coconut source)
    """
    readParen :: Bool -> ReadS a -> ReadS a
    -- readParen(True, g) reads what g reads inside of mandatory parentheses,
    --  and readParen(False, g) inside of optional ones
    """  #485 (line in Coconut source)

    def optional(r: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_1, str])]:  #487 (line in Coconut source)
        return list(g(r)) + list(mandatory_(r))  #488 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(optional, None, lambda: {"str": lambda: str, "_coconut": lambda: _coconut, "_coconut_typevar_A_1": lambda: _coconut_typevar_A_1})  #487 (line in Coconut source)


    def mandatory_(r: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_1, str])]:  #490 (line in Coconut source)
        return [  #491 (line in Coconut source)
            (x, v)  #492 (line in Coconut source)
            for s in _after(["(",], r)  #493 (line in Coconut source)
            for x, t in optional(s)  #494 (line in Coconut source)
            for v in _after([")",], t)]  #495 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(mandatory_, None, lambda: {"str": lambda: str, "_coconut": lambda: _coconut, "_coconut_typevar_A_1": lambda: _coconut_typevar_A_1})  #490 (line in Coconut source)


    return mandatory_ if mandatory else optional  #498 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readParen)  #480 (line in Coconut source)


def readList(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]:  #501 (line in Coconut source)
    """
    readList :: Read a => ReadS [a]
    """  #504 (line in Coconut source)
    return [r for r in reads(s) if (_coconut.isinstance)(r[0], list)]  #505 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readList)  #501 (line in Coconut source)


def _mismatch(x: T.Any, typ: T.Any) -> T.Never:  #508 (line in Coconut source)
    raise ValueError(  #509 (line in Coconut source)
        f"Prelude.read: no parse (expected {getattr(typ, '__name__', typ)} but got {x!r})")  #510 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mismatch)  #508 (line in Coconut source)


@_coconut_tco  #514 (line in Coconut source)
def _convert(x: T.Any, typ: T.Any) -> T.Any:  #514 (line in Coconut source)
    """What was read as x, as a typ."""  #515 (line in Coconut source)
    if typ is None:  #516 (line in Coconut source)
        if (_coconut.isinstance)(x, _Choice):  #517 (line in Coconut source)
            return _coconut_tail_call_of(_choose)(x.options, typ)  #517 (line in Coconut source)
        return _coconut_tail_call_of(_plain)(x)  #517 (line in Coconut source)
    origin, args = type_parts(typ)  #518 (line in Coconut source)
    return _coconut_tail_call_of(_convert_to)(x, origin, args, typ)  #519 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_convert)  #514 (line in Coconut source)


def _is_kind(origin: T.Any, kinds: T.Any) -> bool:  #522 (line in Coconut source)
    return (_coconut.isinstance)(origin, type) and (issubclass)(origin, kinds)  #523 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_kind)  #522 (line in Coconut source)


if TYPE_CHECKING:  #526 (line in Coconut source)
    @_coconut_tco  #526 (line in Coconut source)
    def _convert_to(x: T.Any, origin: T.Any, args: T.Tuple[T.Any, ...], typ: T.Any) -> T.Any:  #526 (line in Coconut source)
        """_convert, for a type with this origin and these arguments."""  #526 (line in Coconut source)

        _coconut_case_instance_5 = _coconut.instance_of(_Choice, _coconut.typing.cast(_Choice, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #529 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_5):  #529 (line in Coconut source)
            _coconut_case_x_17 = x  #529 (line in Coconut source)
            return _choose(_coconut_case_x_17.options, typ)  #529 (line in Coconut source)
        if _coconut.bool():  #530 (line in Coconut source)
            return _plain(x)  #530 (line in Coconut source)
        _coconut_case_item_22 = x  #531 (line in Coconut source)
        if _coconut.bool():  #536 (line in Coconut source)
            _coconut_case_x_18 = _coconut_sentinel  #531 (line in Coconut source)
            _coconut_case_origin_0 = origin  #536 (line in Coconut source)
            if (defines)(_coconut_case_origin_0, "__fromList__"):  #536 (line in Coconut source)
                _coconut_where_elem_0 = tuple[args] if len(args) > 1 else args[0] if args else None  # type: ignore  #539 (line in Coconut source)
                # (going through repr takes a float as the number that was written)
                return method(_coconut_case_origin_0, "__fromList__")([_convert(y, _coconut_where_elem_0) for y in _coconut_case_x_18.listed])  #538 (line in Coconut source)

        _coconut_case_item_23 = x  #541 (line in Coconut source)
        if _coconut.bool():  #546 (line in Coconut source)
            _coconut_case_x_19 = _coconut_case_origin_1 = _coconut_sentinel  #541 (line in Coconut source)
            if (defines)(_coconut_case_origin_1, "__fromRational__"):  #546 (line in Coconut source)
                return method(_coconut_case_origin_1, "__fromRational__")(_Fraction(repr(_coconut_case_x_19)))  #548 (line in Coconut source)
        if _coconut.bool():  #549 (line in Coconut source)
            _coconut_case_x_20 = _coconut_sentinel  #549 (line in Coconut source)
            return _convert_to_any(_coconut_case_x_20, args, typ)  #549 (line in Coconut source)
        _coconut_case_item_24 = x  #550 (line in Coconut source)
        if _coconut.bool():  #551 (line in Coconut source)
            _coconut_case_x_21 = _coconut_case_origin_2 = _coconut_sentinel  #550 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_24, bool)  #551 (line in Coconut source)
            _coconut_case_typ_0 = typ  #555 (line in Coconut source)
            if _coconut_case_origin_2 in (int, float, complex):  #555 (line in Coconut source)
                return _mismatch(_coconut_case_x_21, _coconut_case_typ_0)  #556 (line in Coconut source)
        _coconut_case_item_25 = x  #557 (line in Coconut source)
        if _coconut.bool():  #558 (line in Coconut source)
            _coconut_case_x_22 = _coconut_case_origin_3 = _coconut_sentinel  #557 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_25, int)  #558 (line in Coconut source)
            if _is_kind(_coconut_case_origin_3, (float, _Fraction)):  #562 (line in Coconut source)
                return _coconut_case_origin_3(_coconut_case_x_22)  #562 (line in Coconut source)
        _coconut_case_item_26 = x  #564 (line in Coconut source)
        if _coconut.bool():  #569 (line in Coconut source)
            _coconut_case_x_23 = _coconut_case_origin_4 = _coconut_sentinel  #564 (line in Coconut source)
            if _is_kind(_coconut_case_origin_4, complex):  #569 (line in Coconut source)
                return complex(_coconut_case_x_23)  #569 (line in Coconut source)
        _coconut_case_item_27 = x  #571 (line in Coconut source)
        if _coconut.bool():  #575 (line in Coconut source)
            _coconut_case_x_24 = _coconut_case_origin_5 = _coconut_sentinel  #571 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_27, int)  #575 (line in Coconut source)
            _coconut_case_typ_1 = typ  #575 (line in Coconut source)
            if _is_kind(_coconut_case_origin_5, int) and _coconut_case_origin_5 not in (int, bool):  #576 (line in Coconut source)
                try:  #578 (line in Coconut source)
                    return _coconut_case_origin_5(_coconut_case_x_24)  #579 (line in Coconut source)
                except (ArithmeticError, ValueError):  #580 (line in Coconut source)
                    _mismatch(_coconut_case_x_24, _coconut_case_typ_1)  #581 (line in Coconut source)
                # (bytes are shown as a string of characters up to 255, as in Haskell)

                return None  #571 (line in Coconut source)
        _coconut_case_item_28 = x  #583 (line in Coconut source)
        if _coconut.bool():  #583 (line in Coconut source)
            _coconut_case_x_25 = _coconut_case_origin_6 = _coconut_sentinel  #583 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_28, str)  #583 (line in Coconut source)
            _coconut_case_typ_2 = typ  #583 (line in Coconut source)
            if _is_kind(_coconut_case_origin_6, (bytes, bytearray)):  #583 (line in Coconut source)
                return _coconut_case_origin_6(_coconut_case_x_25, "latin-1") if all((ord(c) < 256 for c in _coconut_case_x_25)) else _mismatch(_coconut_case_x_25, _coconut_case_typ_2)  #584 (line in Coconut source)
        # Python has several types for what Haskell would write as a list
        _coconut_case_item_29 = origin  #586 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #586 (line in Coconut source)
        _coconut_case_item_30 = args  #586 (line in Coconut source)
        if _coconut.bool():  #586 (line in Coconut source)
            _coconut_case_x_26 = _coconut_sentinel  #586 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_30, _coconut.abc.Sequence)  #586 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_30) == 2  #586 (line in Coconut source)
            _coconut_case_item_31 = _coconut_case_item_30[1]  # pyright: ignore[reportGeneralTypeIssues]  #586 (line in Coconut source)
            _coconut_case_elem_0 = _coconut_case_item_30[0]  # pyright: ignore[reportGeneralTypeIssues]  #586 (line in Coconut source)
            if type(_coconut_case_x_26) in (list, tuple):  #591 (line in Coconut source)
                return tuple((_convert(y, _coconut_case_elem_0) for y in _coconut_case_x_26))  #592 (line in Coconut source)
        _coconut_case_item_32 = origin  #593 (line in Coconut source)
        if _coconut.bool():  #593 (line in Coconut source)
            _coconut_case_x_27 = _coconut_case_args_0 = _coconut_sentinel  #593 (line in Coconut source)
            _coconut_case_typ_3 = typ  #593 (line in Coconut source)
            if type(_coconut_case_x_27) is tuple and _coconut_case_args_0 and _coconut_case_args_0[-1] is not ...:  #593 (line in Coconut source)
                return tuple(map(_convert, _coconut_case_x_27, _coconut_case_args_0)) if len(_coconut_case_x_27) == len(_coconut_case_args_0) else _mismatch(_coconut_case_x_27, _coconut_case_typ_3)  #594 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #595 (line in Coconut source)
        _coconut_case_item_33 = args  #595 (line in Coconut source)
        if _coconut.bool():  #600 (line in Coconut source)
            _coconut_case_x_28 = _coconut_case_origin_7 = _coconut_case_elem_1 = _coconut_sentinel  #595 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_33, _coconut.abc.Sequence)  #600 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_33) == 1  #600 (line in Coconut source)
            if type(_coconut_case_x_28) in (list, tuple) and _is_kind(type(_coconut_case_x_28), _coconut_case_origin_7):  #600 (line in Coconut source)
                return type(_coconut_case_x_28)((_convert(y, _coconut_case_elem_1) for y in _coconut_case_x_28))  #601 (line in Coconut source)
        # (the items of a set of pairs look like those of a dict)
        _coconut_case_item_34 = x  #603 (line in Coconut source)
        if _coconut.bool():  #608 (line in Coconut source)
            _coconut_case_x_29 = _coconut_case_origin_8 = _coconut_case_args_1 = _coconut_sentinel  #603 (line in Coconut source)
            if _is_kind(_coconut_case_origin_8, _Set):  #608 (line in Coconut source)
                return (  #610 (line in Coconut source)
                    (frozenset if _coconut_case_origin_8 is frozenset else ident))(  #611 (line in Coconut source)
                    {_convert(y, elem) for y in _coconut_case_x_29.listed for elem in _coconut_case_args_1 or (None,)})  #610 (line in Coconut source)
        _coconut_case_item_35 = x  #613 (line in Coconut source)
        if _coconut.bool():  #613 (line in Coconut source)
            _coconut_case_x_30 = _coconut_case_origin_9 = _coconut_case_args_2 = _coconut_sentinel  #613 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_35, dict)  #613 (line in Coconut source)
            if _is_kind(_coconut_case_origin_9, _Mapping):  #613 (line in Coconut source)
                _coconut_where_key_0, _coconut_where_value_0 = _coconut_case_args_2 or (None, None)  #617 (line in Coconut source)
                return (  #614 (line in Coconut source)
                    (frozendict if _coconut_case_origin_9 is frozendict else ident))(  #615 (line in Coconut source)
                    {_convert(k, _coconut_where_key_0): _convert(v, _coconut_where_value_0) for k, v in _coconut_case_x_30.items()})  #614 (line in Coconut source)

        _coconut_case_x_31 = _coconut_case_origin_10 = _coconut_case_args_3 = _coconut_sentinel  #618 (line in Coconut source)
        if (hasattr)(_coconut_case_x_31, "_fields") and _is_kind(type(_coconut_case_x_31), _coconut_case_origin_10):  #618 (line in Coconut source)
            return type(_coconut_case_x_31)(  #619 (line in Coconut source)
                *map(_convert, tuple.__iter__(_coconut_case_x_31), _types_of_fields(type(_coconut_case_x_31), _coconut_case_args_3, _coconut_case_origin_10)))  #620 (line in Coconut source)
        _coconut_case_item_36 = origin  #622 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(type, _coconut.typing.cast(type, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #622 (line in Coconut source)
        if _coconut.bool():  #626 (line in Coconut source)
            _coconut_case_x_32 = _coconut_case_origin_11 = _coconut_sentinel  #622 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_36, _coconut_case_instance_6)  #626 (line in Coconut source)
            _coconut_case_typ_4 = typ  #626 (line in Coconut source)
            if not getattr(_coconut_case_origin_11, "_is_protocol", False):  #627 (line in Coconut source)
                return _plain(_coconut_case_x_32) if (isinstance)(_coconut_case_x_32, _coconut_case_origin_11) else _mismatch(_coconut_case_x_32, _coconut_case_typ_4)  #629 (line in Coconut source)
        # a type variable, or something else that a value can't be checked against
        _coconut_case_x_33 = _coconut_sentinel  #631 (line in Coconut source)
        return _plain(_coconut_case_x_33)  #631 (line in Coconut source)


else:  #526 (line in Coconut source)
    @_coconut_tco  #526 (line in Coconut source)
    @_coconut_match_params('0 x, origin, args, typ', {"x": 'T.Any', "origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "typ": 'T.Any', "return": 'T.Any'})  #526 (line in Coconut source)
    def _convert_to(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #526 (line in Coconut source)
        """_convert, for a type with this origin and these arguments."""  #526 (line in Coconut source)

        _coconut_match_check_16 = False  # type: _coconut.bool  #526 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #526 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #526 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #526 (line in Coconut source)
        if not _coconut_match_check_16:  #529 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #529 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("x" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("typ" in _coconut_match_kwargs)):  #529 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], _Choice):  #529 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #529 (line in Coconut source)
                    _coconut_match_temp_94 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("typ")  #529 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_match_temp_94  #529 (line in Coconut source)
                    if not _coconut_match_kwargs:  #529 (line in Coconut source)
                        _coconut_match_check_16 = True  #529 (line in Coconut source)
            if _coconut_match_check_16:  #529 (line in Coconut source)
                x = _coconut_match_set_name_x  #529 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #529 (line in Coconut source)

                return _coconut_tail_call_of(_choose)(x.options, typ)  #529 (line in Coconut source)

        if not _coconut_match_check_16:  #530 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #530 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs):  #530 (line in Coconut source)
                if _coconut_match_args[1] == T.Any:  #530 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #530 (line in Coconut source)
                    if not _coconut_match_kwargs:  #530 (line in Coconut source)
                        _coconut_match_check_16 = True  #530 (line in Coconut source)
            if _coconut_match_check_16:  #530 (line in Coconut source)
                x = _coconut_match_set_name_x  #530 (line in Coconut source)

                return _coconut_tail_call_of(_plain)(x)  #530 (line in Coconut source)

        if not _coconut_match_check_16:  #531 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #531 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #531 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], (_ListedDict, _ListedSet)):  #531 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #531 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #531 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[2]  #531 (line in Coconut source)
                    if not _coconut_match_kwargs:  #531 (line in Coconut source)
                        _coconut_match_check_16 = True  #531 (line in Coconut source)
            if _coconut_match_check_16:  #531 (line in Coconut source)
                x = _coconut_match_set_name_x  #531 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #531 (line in Coconut source)
                args = _coconut_match_set_name_args  #531 (line in Coconut source)
                if (defines)(origin, "__fromList__"):  #536 (line in Coconut source)

                    _coconut_where_elem_0 = tuple[args] if len(args) > 1 else args[0] if args else None  # type: ignore  #539 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__fromList__"))([_convert(y, _coconut_where_elem_0) for y in x.listed])  #538 (line in Coconut source)

                else:  #536 (line in Coconut source)
                    _coconut_match_check_16 = False  #531 (line in Coconut source)

        if not _coconut_match_check_16:  #541 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #541 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #541 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], (int, float)):  #541 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #541 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #541 (line in Coconut source)
                    if not _coconut_match_kwargs:  #541 (line in Coconut source)
                        _coconut_match_check_16 = True  #541 (line in Coconut source)
            if _coconut_match_check_16:  #541 (line in Coconut source)
                x = _coconut_match_set_name_x  #541 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #541 (line in Coconut source)
                if (defines)(origin, "__fromRational__"):  #546 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__fromRational__"))(_Fraction(repr(x)))  #548 (line in Coconut source)
                else:  #546 (line in Coconut source)
                    _coconut_match_check_16 = False  #541 (line in Coconut source)

        if not _coconut_match_check_16:  #549 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #549 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("x" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("typ" in _coconut_match_kwargs)):  #549 (line in Coconut source)
                if _coconut_match_args[1] == T.Union:  #549 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #549 (line in Coconut source)
                    _coconut_match_temp_95 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #549 (line in Coconut source)
                    _coconut_match_temp_96 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("typ")  #549 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_95  #549 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_match_temp_96  #549 (line in Coconut source)
                    if not _coconut_match_kwargs:  #549 (line in Coconut source)
                        _coconut_match_check_16 = True  #549 (line in Coconut source)
            if _coconut_match_check_16:  #549 (line in Coconut source)
                x = _coconut_match_set_name_x  #549 (line in Coconut source)
                args = _coconut_match_set_name_args  #549 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #549 (line in Coconut source)

                return _coconut_tail_call_of(_convert_to_any)(x, args, typ)  #549 (line in Coconut source)

        if not _coconut_match_check_16:  #550 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #550 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("typ" in _coconut_match_kwargs)):  #550 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], bool):  #550 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #550 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #550 (line in Coconut source)
                    _coconut_match_temp_97 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("typ")  #550 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_match_temp_97  #550 (line in Coconut source)
                    if not _coconut_match_kwargs:  #550 (line in Coconut source)
                        _coconut_match_check_16 = True  #550 (line in Coconut source)
            if _coconut_match_check_16:  #550 (line in Coconut source)
                x = _coconut_match_set_name_x  #550 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #550 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #550 (line in Coconut source)
                if origin in (int, float, complex):  #555 (line in Coconut source)

                    return _coconut_tail_call_of(_mismatch)(x, typ)  #556 (line in Coconut source)
                else:  #555 (line in Coconut source)
                    _coconut_match_check_16 = False  #550 (line in Coconut source)

        if not _coconut_match_check_16:  #557 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #557 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #557 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], int):  #557 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #557 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #557 (line in Coconut source)
                    if not _coconut_match_kwargs:  #557 (line in Coconut source)
                        _coconut_match_check_16 = True  #557 (line in Coconut source)
            if _coconut_match_check_16:  #557 (line in Coconut source)
                x = _coconut_match_set_name_x  #557 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #557 (line in Coconut source)
                if _is_kind(origin, (float, _Fraction)):  #562 (line in Coconut source)

                    return _coconut_tail_call_of(origin)(x)  #562 (line in Coconut source)
                else:  #562 (line in Coconut source)
                    _coconut_match_check_16 = False  #557 (line in Coconut source)

        if not _coconut_match_check_16:  #564 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #564 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #564 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], (int, float)):  #564 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #564 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #564 (line in Coconut source)
                    if not _coconut_match_kwargs:  #564 (line in Coconut source)
                        _coconut_match_check_16 = True  #564 (line in Coconut source)
            if _coconut_match_check_16:  #564 (line in Coconut source)
                x = _coconut_match_set_name_x  #564 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #564 (line in Coconut source)
                if _is_kind(origin, complex):  #569 (line in Coconut source)

                    return _coconut_tail_call_of(complex)(x)  #569 (line in Coconut source)
                else:  #569 (line in Coconut source)
                    _coconut_match_check_16 = False  #564 (line in Coconut source)

        if not _coconut_match_check_16:  #571 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #571 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("typ" in _coconut_match_kwargs)):  #571 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], int):  #571 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #571 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #571 (line in Coconut source)
                    _coconut_match_temp_98 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("typ")  #571 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_match_temp_98  #571 (line in Coconut source)
                    if not _coconut_match_kwargs:  #571 (line in Coconut source)
                        _coconut_match_check_16 = True  #571 (line in Coconut source)
            if _coconut_match_check_16:  #571 (line in Coconut source)
                x = _coconut_match_set_name_x  #571 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #571 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #571 (line in Coconut source)
                if _is_kind(origin, int) and origin not in (int, bool):  #576 (line in Coconut source)

                    try:  #578 (line in Coconut source)
                        return origin(x)  #579 (line in Coconut source)
                    except (ArithmeticError, ValueError):  #580 (line in Coconut source)
                        _mismatch(x, typ)  #581 (line in Coconut source)

                else:  #576 (line in Coconut source)
                    _coconut_match_check_16 = False  #571 (line in Coconut source)

        if not _coconut_match_check_16:  #583 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #583 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("typ" in _coconut_match_kwargs)):  #583 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], str):  #583 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #583 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #583 (line in Coconut source)
                    _coconut_match_temp_99 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("typ")  #583 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_match_temp_99  #583 (line in Coconut source)
                    if not _coconut_match_kwargs:  #583 (line in Coconut source)
                        _coconut_match_check_16 = True  #583 (line in Coconut source)
            if _coconut_match_check_16:  #583 (line in Coconut source)
                x = _coconut_match_set_name_x  #583 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #583 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #583 (line in Coconut source)
                if _is_kind(origin, (bytes, bytearray)):  #583 (line in Coconut source)

                    if all((ord(c) < 256 for c in x)):  #584 (line in Coconut source)
                        return _coconut_tail_call_of(origin)(x, "latin-1")  #584 (line in Coconut source)
                    return _coconut_tail_call_of(_mismatch)(x, typ)  #584 (line in Coconut source)

                else:  #583 (line in Coconut source)
                    _coconut_match_check_16 = False  #583 (line in Coconut source)

        if not _coconut_match_check_16:  #586 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #586 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs):  #586 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #586 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #586 (line in Coconut source)
                    _coconut_match_temp_100 = _coconut_match_args[2]  #586 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_100, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_100, _coconut.list) or _coconut.isinstance(_coconut_match_temp_100, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_100, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_100) == 2):  #586 (line in Coconut source)
                        _coconut_match_set_name_elem = _coconut_match_temp_100[0]  #586 (line in Coconut source)
                        if _coconut_match_temp_100[1] == ...:  #586 (line in Coconut source)
                            if not _coconut_match_kwargs:  #586 (line in Coconut source)
                                _coconut_match_check_16 = True  #586 (line in Coconut source)
            if _coconut_match_check_16:  #586 (line in Coconut source)
                x = _coconut_match_set_name_x  #586 (line in Coconut source)
                elem = _coconut_match_set_name_elem  #586 (line in Coconut source)
                if type(x) in (list, tuple):  #591 (line in Coconut source)
                    if _coconut_match_check_16 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_100, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_100, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_100, _coconut.str_like_types)):  #586 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(x, ==tuple, (elem, ==...), _, if type(x) in (list, tuple))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #586 (line in Coconut source)

                    return tuple((_convert(y, elem) for y in x))  #592 (line in Coconut source)
                else:  #591 (line in Coconut source)
                    _coconut_match_check_16 = False  #586 (line in Coconut source)

        if not _coconut_match_check_16:  #593 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #593 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("x" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("typ" in _coconut_match_kwargs)):  #593 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #593 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #593 (line in Coconut source)
                    _coconut_match_temp_101 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #593 (line in Coconut source)
                    _coconut_match_temp_102 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("typ")  #593 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_101  #593 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_match_temp_102  #593 (line in Coconut source)
                    if not _coconut_match_kwargs:  #593 (line in Coconut source)
                        _coconut_match_check_16 = True  #593 (line in Coconut source)
            if _coconut_match_check_16:  #593 (line in Coconut source)
                x = _coconut_match_set_name_x  #593 (line in Coconut source)
                args = _coconut_match_set_name_args  #593 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #593 (line in Coconut source)
                if type(x) is tuple and args and args[-1] is not ...:  #593 (line in Coconut source)

                    if len(x) == len(args):  #594 (line in Coconut source)
                        return tuple(map(_convert, x, args))  #594 (line in Coconut source)
                    return _coconut_tail_call_of(_mismatch)(x, typ)  #594 (line in Coconut source)
                else:  #593 (line in Coconut source)
                    _coconut_match_check_16 = False  #593 (line in Coconut source)

        if not _coconut_match_check_16:  #595 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #595 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #595 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #595 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #595 (line in Coconut source)
                _coconut_match_temp_103 = _coconut_match_args[2]  #595 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_103, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_103, _coconut.list) or _coconut.isinstance(_coconut_match_temp_103, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_103, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_103) == 1):  #595 (line in Coconut source)
                    _coconut_match_set_name_elem = _coconut_match_temp_103[0]  #595 (line in Coconut source)
                    if not _coconut_match_kwargs:  #595 (line in Coconut source)
                        _coconut_match_check_16 = True  #595 (line in Coconut source)
            if _coconut_match_check_16:  #595 (line in Coconut source)
                x = _coconut_match_set_name_x  #595 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #595 (line in Coconut source)
                elem = _coconut_match_set_name_elem  #595 (line in Coconut source)
                if type(x) in (list, tuple) and _is_kind(type(x), origin):  #600 (line in Coconut source)
                    if _coconut_match_check_16 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_103, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_103, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_103, _coconut.str_like_types)):  #595 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(x, origin, (elem,), _, if type(x) in (list, tuple) and _is_kind(type(x), origin))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #595 (line in Coconut source)

                    return _coconut_tail_call_of(type(x))((_convert(y, elem) for y in x))  #601 (line in Coconut source)

                else:  #600 (line in Coconut source)
                    _coconut_match_check_16 = False  #595 (line in Coconut source)

        if not _coconut_match_check_16:  #603 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #603 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #603 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], (_ListedDict, _ListedSet)):  #603 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #603 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #603 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[2]  #603 (line in Coconut source)
                    if not _coconut_match_kwargs:  #603 (line in Coconut source)
                        _coconut_match_check_16 = True  #603 (line in Coconut source)
            if _coconut_match_check_16:  #603 (line in Coconut source)
                x = _coconut_match_set_name_x  #603 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #603 (line in Coconut source)
                args = _coconut_match_set_name_args  #603 (line in Coconut source)
                if _is_kind(origin, _Set):  #608 (line in Coconut source)

                    return _coconut_tail_call_of(((frozenset if origin is frozenset else ident)))(  #611 (line in Coconut source)
                        {_convert(y, elem) for y in x.listed for elem in args or (None,)})  #610 (line in Coconut source)
                else:  #608 (line in Coconut source)
                    _coconut_match_check_16 = False  #603 (line in Coconut source)

        if not _coconut_match_check_16:  #613 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #613 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #613 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], dict):  #613 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #613 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #613 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[2]  #613 (line in Coconut source)
                    if not _coconut_match_kwargs:  #613 (line in Coconut source)
                        _coconut_match_check_16 = True  #613 (line in Coconut source)
            if _coconut_match_check_16:  #613 (line in Coconut source)
                x = _coconut_match_set_name_x  #613 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #613 (line in Coconut source)
                args = _coconut_match_set_name_args  #613 (line in Coconut source)
                if _is_kind(origin, _Mapping):  #613 (line in Coconut source)

                    _coconut_where_key_0, _coconut_where_value_0 = args or (None, None)  #617 (line in Coconut source)
                    return _coconut_tail_call_of(((frozendict if origin is frozendict else ident)))(  #615 (line in Coconut source)
                        {_convert(k, _coconut_where_key_0): _convert(v, _coconut_where_value_0) for k, v in x.items()})  #614 (line in Coconut source)

                else:  #613 (line in Coconut source)
                    _coconut_match_check_16 = False  #613 (line in Coconut source)

        if not _coconut_match_check_16:  #618 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #618 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #618 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #618 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #618 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[2]  #618 (line in Coconut source)
                if not _coconut_match_kwargs:  #618 (line in Coconut source)
                    _coconut_match_check_16 = True  #618 (line in Coconut source)
            if _coconut_match_check_16:  #618 (line in Coconut source)
                x = _coconut_match_set_name_x  #618 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #618 (line in Coconut source)
                args = _coconut_match_set_name_args  #618 (line in Coconut source)
                if (hasattr)(x, "_fields") and _is_kind(type(x), origin):  #618 (line in Coconut source)

                    return _coconut_tail_call_of(type(x))(  #619 (line in Coconut source)
                        *map(_convert, tuple.__iter__(x), _types_of_fields(type(x), args, origin)))  #620 (line in Coconut source)
                else:  #618 (line in Coconut source)
                    _coconut_match_check_16 = False  #618 (line in Coconut source)

        if not _coconut_match_check_16:  #622 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #622 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("typ" in _coconut_match_kwargs)):  #622 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #622 (line in Coconut source)
                _coconut_match_temp_104 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("typ")  #622 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[1], type):  #622 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #622 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_match_temp_104  #622 (line in Coconut source)
                    if not _coconut_match_kwargs:  #622 (line in Coconut source)
                        _coconut_match_check_16 = True  #622 (line in Coconut source)
            if _coconut_match_check_16:  #622 (line in Coconut source)
                x = _coconut_match_set_name_x  #622 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #622 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #622 (line in Coconut source)
                if not getattr(origin, "_is_protocol", False):  #627 (line in Coconut source)

                    if (isinstance)(x, origin):  #629 (line in Coconut source)
                        return _coconut_tail_call_of(_plain)(x)  #629 (line in Coconut source)
                    return _coconut_tail_call_of(_mismatch)(x, typ)  #629 (line in Coconut source)

                else:  #627 (line in Coconut source)
                    _coconut_match_check_16 = False  #622 (line in Coconut source)

        if not _coconut_match_check_16:  #631 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #631 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs):  #631 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #631 (line in Coconut source)
                if not _coconut_match_kwargs:  #631 (line in Coconut source)
                    _coconut_match_check_16 = True  #631 (line in Coconut source)
            if _coconut_match_check_16:  #631 (line in Coconut source)
                x = _coconut_match_set_name_x  #631 (line in Coconut source)

                return _coconut_tail_call_of(_plain)(x)  #631 (line in Coconut source)



        if _coconut_match_check_16 is False:  #526 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _convert_to', _coconut_match_args, _coconut_match_kwargs)  #526 (line in Coconut source)




@_coconut_tco  #634 (line in Coconut source)
def _choose(options: T.List[T.Any], typ: T.Any) -> T.Any:  #634 (line in Coconut source)
    """The one of the options that fits a type."""  #635 (line in Coconut source)
    results = [safe_call(_convert, x, typ) for x in options]  #636 (line in Coconut source)
    found = [r.result for r in results if r]  #637 (line in Coconut source)
    if len(found) > 1 or any(((_coconut.isinstance)(r.error, _Ambiguous) for r in results)):  #638 (line in Coconut source)
        _ambiguous()  #639 (line in Coconut source)
    if found:  #640 (line in Coconut source)
        return found[0]  #640 (line in Coconut source)
    return _coconut_tail_call_of(_mismatch)(options[0], typ)  #640 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_choose)  #634 (line in Coconut source)


def _convert_to_any(x: T.Any, types: T.Tuple[T.Any, ...], typ: T.Any) -> T.Any:  #643 (line in Coconut source)
    """What was read as x, as the type of a union that needs no conversion, or else as the first that fits."""  #644 (line in Coconut source)
    converted = [r.result for r in (safe_call(_convert, x, tp) for tp in types) if r]  #645 (line in Coconut source)
    if not converted:  #646 (line in Coconut source)
        _mismatch(x, typ)  #647 (line in Coconut source)
    return next((y for y in converted if type(y) is type(x) and y == x), converted[0])  #648 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_convert_to_any)  #643 (line in Coconut source)


def _types_of_fields(  #651 (line in Coconut source)
    cls: T.Any,  #652 (line in Coconut source)
    args: T.Tuple[T.Any, ...],  #653 (line in Coconut source)
    owner: T.Any  #654 (line in Coconut source)
    ) -> T.Tuple[T.Any, ...]:  #655 (line in Coconut source)
    """The types of cls's fields, or None for each if its annotations can't be resolved (as for a local type)."""  #656 (line in Coconut source)
    types = safe_call(field_types, cls, args, owner).result_or(None)  #657 (line in Coconut source)
    return (None,) * len(cls._fields) if types is None else tuple(types.values())  #658 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_types_of_fields)  #651 (line in Coconut source)


@_coconut_tco  #661 (line in Coconut source)
def _constructors(origin: T.Any) -> T.Tuple[T.Any, ...]:  #661 (line in Coconut source)
    """A type's constructors, if it has any."""  #662 (line in Coconut source)
    return _coconut_tail_call_of(safe_call(constructors_of, origin).result_or)(())  #663 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_constructors)  #661 (line in Coconut source)


@_coconut_tco  #666 (line in Coconut source)
def _reads_itself(typ: T.Any) -> bool:  #666 (line in Coconut source)
    """Whether a type has a Read instance of its own."""  #667 (line in Coconut source)
    if TYPE_CHECKING:  #668 (line in Coconut source)
        return (defines)(unalias(typ), "__readsPrec__") or (defines)(type_parts(typ)[0], "__readsAs__")  #668 (line in Coconut source)
    else:  #668 (line in Coconut source)
        _coconut_tail_operand_1 = (defines)(unalias(typ), "__readsPrec__")  #668 (line in Coconut source)
        if _coconut_tail_operand_1:  #668 (line in Coconut source)
            return _coconut_tail_operand_1  #668 (line in Coconut source)
        return _coconut_tail_call_of((defines))(type_parts(typ)[0], "__readsAs__")  #668 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reads_itself)  #666 (line in Coconut source)


if TYPE_CHECKING:  #671 (line in Coconut source)
    def _holds_readers(typ: T.Any, seen: _coconut.typing.Sequence[T.Any]) -> bool:  #671 (line in Coconut source)
        """Whether a type has one that reads itself anywhere inside of it, besides those in seen."""  #671 (line in Coconut source)

        _coconut_case_item_37 = typ  #674 (line in Coconut source)
        if _coconut.bool():  #674 (line in Coconut source)
            return False  #674 (line in Coconut source)
        _coconut_case_typ_5 = _coconut_sentinel  #675 (line in Coconut source)
        if _coconut_case_typ_5 in seen:  #675 (line in Coconut source)
            return False  #675 (line in Coconut source)
        _coconut_case_typ_6 = _coconut_sentinel  #676 (line in Coconut source)
        if _reads_itself(_coconut_case_typ_6):  #676 (line in Coconut source)
            return True  #676 (line in Coconut source)
        _coconut_case_typ_7 = _coconut_sentinel  #677 (line in Coconut source)
        _coconut_where_origin_0, _coconut_where_args_0 = type_parts(_coconut_case_typ_7)  #685 (line in Coconut source)


        return any(  #677 (line in Coconut source)
            (_holds_readers(tp, [*seen, _coconut_case_typ_7])  #678 (line in Coconut source)
            for tp in (*_coconut_where_args_0, *(  #679 (line in Coconut source)
                tp  #680 (line in Coconut source)
                for con in _constructors(_coconut_where_origin_0)  #681 (line in Coconut source)
                for tp in _types_of_fields(con, _coconut_where_args_0, _coconut_where_origin_0)))))  #682 (line in Coconut source)

else:  #671 (line in Coconut source)
    @_coconut_match_params('0 typ, seen', {"typ": 'T.Any', "seen": '_coconut.typing.Sequence[T.Any]', "return": 'bool'})  #671 (line in Coconut source)
    def _holds_readers(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #671 (line in Coconut source)
        """Whether a type has one that reads itself anywhere inside of it, besides those in seen."""  #671 (line in Coconut source)

        _coconut_match_check_17 = False  # type: _coconut.bool  #671 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #671 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #671 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #671 (line in Coconut source)
        if not _coconut_match_check_17:  #674 (line in Coconut source)
            if _coconut_match_args_len == 2:  #674 (line in Coconut source)
                _coconut_match_temp_105 = _coconut_match_args[0]  #674 (line in Coconut source)
                if not _coconut_match_kwargs:  #674 (line in Coconut source)
                    _coconut_match_check_17 = True  #674 (line in Coconut source)
            if _coconut_match_check_17:  #674 (line in Coconut source)
                _coconut_match_check_17 = False  #674 (line in Coconut source)
                if not _coconut_match_check_17:  #674 (line in Coconut source)
                    if _coconut_match_temp_105 is None:  #674 (line in Coconut source)
                        _coconut_match_check_17 = True  #674 (line in Coconut source)

                if not _coconut_match_check_17:  #674 (line in Coconut source)
                    if _coconut_match_temp_105 == T.Any:  #674 (line in Coconut source)
                        _coconut_match_check_17 = True  #674 (line in Coconut source)

                if not _coconut_match_check_17:  #674 (line in Coconut source)
                    if _coconut_match_temp_105 == ...:  #674 (line in Coconut source)
                        _coconut_match_check_17 = True  #674 (line in Coconut source)

            if _coconut_match_check_17:  #674 (line in Coconut source)

                return False  #674 (line in Coconut source)

        if not _coconut_match_check_17:  #675 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #675 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("typ" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("seen" in _coconut_match_kwargs)):  #675 (line in Coconut source)
                _coconut_match_temp_106 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("typ")  #675 (line in Coconut source)
                _coconut_match_temp_107 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("seen")  #675 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_match_temp_106  #675 (line in Coconut source)
                _coconut_match_set_name_seen = _coconut_match_temp_107  #675 (line in Coconut source)
                if not _coconut_match_kwargs:  #675 (line in Coconut source)
                    _coconut_match_check_17 = True  #675 (line in Coconut source)
            if _coconut_match_check_17:  #675 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #675 (line in Coconut source)
                seen = _coconut_match_set_name_seen  #675 (line in Coconut source)
                if typ in seen:  #675 (line in Coconut source)

                    return False  #675 (line in Coconut source)
                else:  #675 (line in Coconut source)
                    _coconut_match_check_17 = False  #675 (line in Coconut source)

        if not _coconut_match_check_17:  #676 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #676 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("typ" not in _coconut_match_kwargs):  #676 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_match_args[0]  #676 (line in Coconut source)
                if not _coconut_match_kwargs:  #676 (line in Coconut source)
                    _coconut_match_check_17 = True  #676 (line in Coconut source)
            if _coconut_match_check_17:  #676 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #676 (line in Coconut source)
                if _reads_itself(typ):  #676 (line in Coconut source)

                    return True  #676 (line in Coconut source)
                else:  #676 (line in Coconut source)
                    _coconut_match_check_17 = False  #676 (line in Coconut source)

        if not _coconut_match_check_17:  #677 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #677 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("typ" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("seen" in _coconut_match_kwargs)):  #677 (line in Coconut source)
                _coconut_match_temp_108 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("typ")  #677 (line in Coconut source)
                _coconut_match_temp_109 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("seen")  #677 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_match_temp_108  #677 (line in Coconut source)
                _coconut_match_set_name_seen = _coconut_match_temp_109  #677 (line in Coconut source)
                if not _coconut_match_kwargs:  #677 (line in Coconut source)
                    _coconut_match_check_17 = True  #677 (line in Coconut source)
            if _coconut_match_check_17:  #677 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #677 (line in Coconut source)
                seen = _coconut_match_set_name_seen  #677 (line in Coconut source)

                _coconut_where_origin_0, _coconut_where_args_0 = type_parts(typ)  #685 (line in Coconut source)


                return any(  #677 (line in Coconut source)
                    (_holds_readers(tp, [*seen, typ])  #678 (line in Coconut source)
                    for tp in (*_coconut_where_args_0, *(  #679 (line in Coconut source)
                        tp  #680 (line in Coconut source)
                        for con in _constructors(_coconut_where_origin_0)  #681 (line in Coconut source)
                        for tp in _types_of_fields(con, _coconut_where_args_0, _coconut_where_origin_0)))))  #682 (line in Coconut source)


        if _coconut_match_check_17 is False:  #671 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _holds_readers', _coconut_match_args, _coconut_match_kwargs)  #671 (line in Coconut source)




def _read_parts(  #688 (line in Coconut source)
    d: int,  #689 (line in Coconut source)
    parts: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut.typing.Sequence[str], T.Any])],  #690 (line in Coconut source)
    s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], str])]:  #691 (line in Coconut source)
    """Read a value of each of some types, each after some tokens."""  #693 (line in Coconut source)
    if TYPE_CHECKING:  #694 (line in Coconut source)
        _coconut_lambda_0 = (lambda states, _coconut_lambda_arg_1: ([([  #695 (line in Coconut source)
                (acc + (x,), v)  #696 (line in Coconut source)
                for acc, t in states  #697 (line in Coconut source)
                for u in _after(tokens, t)  #698 (line in Coconut source)
                for x, v in _reads_as(d, typ, u)]) for  #699 (line in Coconut source)
            [tokens, typ] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #695 (line in Coconut source)
    else:  #694 (line in Coconut source)
        @_coconut_match_params('2 states, _coconut_match_arg_1')  #694 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #694 (line in Coconut source)
            if TYPE_CHECKING:  #694 (line in Coconut source)
                _coconut_match_set_name_states = _coconut_sentinel  #694 (line in Coconut source)
                _coconut_match_set_name_tokens = _coconut_sentinel  #694 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_sentinel  #694 (line in Coconut source)
                states = _coconut_sentinel  #694 (line in Coconut source)
                tokens = _coconut_sentinel  #694 (line in Coconut source)
                typ = _coconut_sentinel  #694 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #694 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #694 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("states" not in _coconut_match_kwargs)):  #694 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (states, (tokens, typ))', _coconut_match_args, _coconut_match_kwargs)  #694 (line in Coconut source)
            _coconut_match_set_name_states = _coconut_match_args[0]  #694 (line in Coconut source)
            _coconut_match_temp_110 = _coconut_match_args[1]  #694 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_110, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_110, _coconut.list) or _coconut.isinstance(_coconut_match_temp_110, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_110, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_110) == 2)):  #694 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (states, (tokens, typ))', _coconut_match_args, _coconut_match_kwargs)  #694 (line in Coconut source)
            _coconut_match_set_name_tokens = _coconut_match_temp_110[0]  #694 (line in Coconut source)
            _coconut_match_set_name_typ = _coconut_match_temp_110[1]  #694 (line in Coconut source)
            if _coconut_match_kwargs:  #694 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (states, (tokens, typ))', _coconut_match_args, _coconut_match_kwargs)  #694 (line in Coconut source)
            states = _coconut_match_set_name_states  #694 (line in Coconut source)
            tokens = _coconut_match_set_name_tokens  #694 (line in Coconut source)
            typ = _coconut_match_set_name_typ  #694 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_110, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_110, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_110, _coconut.str_like_types)):  #694 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (states, (tokens, typ))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #694 (line in Coconut source)
            return [(acc + (x,), v)  #696 (line in Coconut source)
                    for acc, t in states  #697 (line in Coconut source)
                    for u in _after(tokens, t)  #698 (line in Coconut source)
                    for x, v in _reads_as(d, typ, u)]  #699 (line in Coconut source)

    return reduce(  #694 (line in Coconut source)
        (((lambda states, _coconut_lambda_arg_1: ([([  #695 (line in Coconut source)
            (acc + (x,), v)  #696 (line in Coconut source)
            for acc, t in states  #697 (line in Coconut source)
            for u in _after(tokens, t)  #698 (line in Coconut source)
            for x, v in _reads_as(d, typ, u)]) for  #699 (line in Coconut source)
        [tokens, typ] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #695 (line in Coconut source)
        parts,  #701 (line in Coconut source)
        [((), s),])  #702 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_parts)  #688 (line in Coconut source)


def _read_typed_constructor(  #706 (line in Coconut source)
    d: int,  #707 (line in Coconut source)
    con: T.Any,  #708 (line in Coconut source)
    types: T.Tuple[T.Any, ...],  #709 (line in Coconut source)
    s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #710 (line in Coconut source)
    """_read_constructor, for one whose fields read themselves, starting from its name."""  #712 (line in Coconut source)
    _coconut_where_record_0 = getattr(con, "__record_syntax__", False) and bool(con._fields)  #727 (line in Coconut source)


    return [  #713 (line in Coconut source)
        (con(*xs), u)  #714 (line in Coconut source)
        for token, rest in lex(s)  #715 (line in Coconut source)
        if token == con.__name__  #716 (line in Coconut source)
        for xs, t in (  #717 (line in Coconut source)
            _read_parts(0, [  #718 (line in Coconut source)
                (["," if i else "{", name, "="], tp)  #719 (line in Coconut source)
                for i, (name, tp) in enumerate(zip(con._fields, types))]  #720 (line in Coconut source)
            , rest)  #721 (line in Coconut source)
            if  #722 (line in Coconut source)
            _coconut_where_record_0 else _read_parts(11, [([], tp) for tp in types], rest))  #723 (line in Coconut source)
        for u in _after(["}",] if _coconut_where_record_0 else [], t)  #725 (line in Coconut source)
        ] if d <= (11 if _coconut_where_record_0 else 10) or not types else []  #726 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_typed_constructor)  #706 (line in Coconut source)


if TYPE_CHECKING:  #730 (line in Coconut source)
    @_coconut_tco  #730 (line in Coconut source)
    def _read_typed_items(close: str, elem: T.Any, states: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], str])], done: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]:  #730 (line in Coconut source)
        """_read_items, for items that read themselves."""  #730 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((states,)))  #738 (line in Coconut source)
        if _coconut.isinstance(states, _coconut.abc.Sequence) and not _coconut.isinstance(states, (_coconut.str, _coconut.bytes)) and _coconut.len(states) == 0:  #738 (line in Coconut source)
            return done  #738 (line in Coconut source)
        return _read_typed_items(  #739 (line in Coconut source)
            close,  #740 (line in Coconut source)
            elem, [  #741 (line in Coconut source)
                (acc + (x,), u)  #743 (line in Coconut source)
                for acc, t in states  #744 (line in Coconut source)
                for v in _after([",",], t)  #745 (line in Coconut source)
                for x, u in _reads_as(0, elem, v)],  #746 (line in Coconut source)
            list(done) + [  #748 (line in Coconut source)
                (list(acc), end) for acc, t in states for end in _after([close,], t)])  #749 (line in Coconut source)


else:  #730 (line in Coconut source)
    @_coconut_tco  #730 (line in Coconut source)
    @_coconut_match_params('0 close, elem, states, done', {"close": 'str', "elem": 'T.Any', "states": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], str])]', "done": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]'})  #730 (line in Coconut source)
    def _read_typed_items(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #730 (line in Coconut source)
        """_read_items, for items that read themselves."""  #730 (line in Coconut source)
        def _coconut_mock_3(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #730 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #730 (line in Coconut source)
        while True:  #730 (line in Coconut source)

            _coconut_match_check_18 = False  # type: _coconut.bool  #730 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #730 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #730 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #730 (line in Coconut source)
            if not _coconut_match_check_18:  #738 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #738 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("done" in _coconut_match_kwargs)):  #738 (line in Coconut source)
                    _coconut_match_temp_111 = _coconut_match_args[2]  #738 (line in Coconut source)
                    _coconut_match_temp_112 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("done")  #738 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_111, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_111, _coconut.list) or _coconut.isinstance(_coconut_match_temp_111, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_111, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_111) == 0):  #738 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_112  #738 (line in Coconut source)
                        if not _coconut_match_kwargs:  #738 (line in Coconut source)
                            _coconut_match_check_18 = True  #738 (line in Coconut source)
                if _coconut_match_check_18:  #738 (line in Coconut source)
                    done = _coconut_match_set_name_done  #738 (line in Coconut source)
                    if _coconut_match_check_18 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_111, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_111, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_111, _coconut.str_like_types)):  #738 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, _, [], done)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #738 (line in Coconut source)

                    return done  #738 (line in Coconut source)

            if not _coconut_match_check_18:  #739 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #739 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("close" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("elem" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("states" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("done" in _coconut_match_kwargs)):  #739 (line in Coconut source)
                    _coconut_match_temp_113 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("close")  #739 (line in Coconut source)
                    _coconut_match_temp_114 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("elem")  #739 (line in Coconut source)
                    _coconut_match_temp_115 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("states")  #739 (line in Coconut source)
                    _coconut_match_temp_116 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("done")  #739 (line in Coconut source)
                    _coconut_match_set_name_close = _coconut_match_temp_113  #739 (line in Coconut source)
                    _coconut_match_set_name_elem = _coconut_match_temp_114  #739 (line in Coconut source)
                    _coconut_match_set_name_states = _coconut_match_temp_115  #739 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_temp_116  #739 (line in Coconut source)
                    if not _coconut_match_kwargs:  #739 (line in Coconut source)
                        _coconut_match_check_18 = True  #739 (line in Coconut source)
                if _coconut_match_check_18:  #739 (line in Coconut source)
                    close = _coconut_match_set_name_close  #739 (line in Coconut source)
                    elem = _coconut_match_set_name_elem  #739 (line in Coconut source)
                    states = _coconut_match_set_name_states  #739 (line in Coconut source)
                    done = _coconut_match_set_name_done  #739 (line in Coconut source)

                    try:  #739 (line in Coconut source)
                        _coconut_tre_check_0 = _read_typed_items is _coconut_recursive_func_3  #739 (line in Coconut source)
                    except _coconut.NameError:  #739 (line in Coconut source)
                        _coconut_tre_check_0 = False  #739 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #739 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_3(close, elem, [  #739 (line in Coconut source)
                                (acc + (x,), u)  #743 (line in Coconut source)
                                for acc, t in states  #744 (line in Coconut source)
                                for v in _after([",",], t)  #745 (line in Coconut source)
                                for x, u in _reads_as(0, elem, v)],  #746 (line in Coconut source)
                            list(done) + [  #748 (line in Coconut source)
                                (list(acc), end) for acc, t in states for end in _after([close,], t)])  #749 (line in Coconut source)
                        continue  #739 (line in Coconut source)
                    else:  #739 (line in Coconut source)
                        return _coconut_tail_call_of(_read_typed_items)(  #739 (line in Coconut source)
                            close,  #740 (line in Coconut source)
                            elem, [  #741 (line in Coconut source)
                                (acc + (x,), u)  #743 (line in Coconut source)
                                for acc, t in states  #744 (line in Coconut source)
                                for v in _after([",",], t)  #745 (line in Coconut source)
                                for x, u in _reads_as(0, elem, v)],  #746 (line in Coconut source)
                            list(done) + [  #748 (line in Coconut source)
                                (list(acc), end) for acc, t in states for end in _after([close,], t)])  #749 (line in Coconut source)




            if _coconut_match_check_18 is False:  #730 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _read_typed_items', _coconut_match_args, _coconut_match_kwargs)  #730 (line in Coconut source)
            return None  #730 (line in Coconut source)

    _coconut_recursive_func_3 = _read_typed_items  #730 (line in Coconut source)



def _read_typed_sequence(d: int, elem: T.Any, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #754 (line in Coconut source)
    """Read a list, or a tuple of any length, whose items read themselves."""  #755 (line in Coconut source)
    def _coconut_where_items_0(opening: str, close: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #756 (line in Coconut source)
        return [r  #762 (line in Coconut source)
            for t in _after([opening,], s)  #763 (line in Coconut source)
            for r in (  #764 (line in Coconut source)
                [([], end) for end in _after([close,], t)] or _read_typed_items(  #765 (line in Coconut source)
                    close, elem, [((x,), u) for x, u in _reads_as(0, elem, t)], []))]  #766 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_items_0, None, lambda: {"str": lambda: str, "_coconut": lambda: _coconut, "T": lambda: T})  #761 (line in Coconut source)


    return [  #756 (line in Coconut source)
        *_coconut_where_items_0("[", "]"),  #757 (line in Coconut source)
        *((tuple(xs), u) for xs, u in _coconut_where_items_0("(", ")") if len(xs) != 1),  #758 (line in Coconut source)
        *(_read_parts(11, [(["MkSolo",], elem),], s) if d <= 10 else [])]  #759 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_typed_sequence)  #754 (line in Coconut source)


if TYPE_CHECKING:  #772 (line in Coconut source)
    @_coconut_tco  #772 (line in Coconut source)
    def _read_inside(d: int, typ: T.Any, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #772 (line in Coconut source)
        """Read a value of a type that has others inside of it that read themselves."""  #772 (line in Coconut source)

        _coconut_case_typ_8 = typ  #775 (line in Coconut source)
        if type_parts(_coconut_case_typ_8)[0] is T.Union:  #775 (line in Coconut source)
            return list(  #775 (line in Coconut source)
                # (what several of them can read is of the first one)
                collectby(_coconut.operator.itemgetter((1)), [  #777 (line in Coconut source)
                    (x, t)  #778 (line in Coconut source)
                    for tp in type_parts(_coconut_case_typ_8)[1]  #779 (line in Coconut source)
                    for x, t in _reads_as(d, tp, s)  #780 (line in Coconut source)
                    if safe_call(_convert, x, tp)]  #781 (line in Coconut source)
                , reduce_func=lambda x, _: x).values())  #782 (line in Coconut source)
        _coconut_case_typ_9 = _coconut_sentinel  #784 (line in Coconut source)
        if type_parts(_coconut_case_typ_9)[0] is tuple and len(type_parts(_coconut_case_typ_9)[1]) > 1 and ... not in type_parts(_coconut_case_typ_9)[1]:  #788 (line in Coconut source)
            return [(xs, u)  #792 (line in Coconut source)
                for xs, t in _read_parts(0, [  #793 (line in Coconut source)
                    (["," if i else "(",], tp) for i, tp in enumerate(type_parts(_coconut_case_typ_9)[1])]  #794 (line in Coconut source)
                , s)  #795 (line in Coconut source)
                for u in _after([")",], t)]  #796 (line in Coconut source)
        _coconut_case_typ_10 = _coconut_sentinel  #798 (line in Coconut source)
        if _is_kind(list, type_parts(_coconut_case_typ_10)[0]) or type_parts(_coconut_case_typ_10)[0] is tuple:  #802 (line in Coconut source)
            return _read_typed_sequence(d, list(type_parts(_coconut_case_typ_10)[1])[0], s)  #804 (line in Coconut source)
        _coconut_case_typ_11 = _coconut_sentinel  #805 (line in Coconut source)
        if _is_kind(type_parts(_coconut_case_typ_11)[0], (_Mapping, _Set)) or (defines)(type_parts(_coconut_case_typ_11)[0], "__fromList__"):  #809 (line in Coconut source)
            _coconut_where_args_1 = type_parts(_coconut_case_typ_11)[1]  #817 (line in Coconut source)
            _coconut_where_item_0 = _coconut_where_args_1[0] if len(_coconut_where_args_1) == 1 else T.cast(T.Any, tuple)[_coconut_where_args_1]  #818 (line in Coconut source)
            return [(_from_list(items), u)  #812 (line in Coconut source)
                for t in _after(["fromList",], s)  #813 (line in Coconut source)
                if d <= 10  #814 (line in Coconut source)
                for items, u in _reads_as(11, T.List[_coconut_where_item_0], t)]  #815 (line in Coconut source)

        _coconut_case_typ_12 = _coconut_sentinel  #819 (line in Coconut source)
        if _constructors(type_parts(_coconut_case_typ_12)[0]):  #819 (line in Coconut source)
            _coconut_where_origin_1, _coconut_where_args_2 = type_parts(_coconut_case_typ_12)  #824 (line in Coconut source)
            return [r  #820 (line in Coconut source)
                for con in _constructors(_coconut_where_origin_1)  #821 (line in Coconut source)
                for r in _read_typed_constructor(d, con, _types_of_fields(con, _coconut_where_args_2, _coconut_where_origin_1), s)]  #822 (line in Coconut source)

        return _reads_prec(d, s)  #825 (line in Coconut source)


else:  #772 (line in Coconut source)
    @_coconut_tco  #772 (line in Coconut source)
    @_coconut_match_params('0 d, typ, s', {"d": 'int', "typ": 'T.Any', "s": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #772 (line in Coconut source)
    def _read_inside(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #772 (line in Coconut source)
        """Read a value of a type that has others inside of it that read themselves."""  #772 (line in Coconut source)

        _coconut_match_check_19 = False  # type: _coconut.bool  #772 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #772 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #772 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #772 (line in Coconut source)
        if not _coconut_match_check_19:  #775 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #775 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("typ" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #775 (line in Coconut source)
                _coconut_match_temp_117 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #775 (line in Coconut source)
                _coconut_match_temp_118 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ")  #775 (line in Coconut source)
                _coconut_match_temp_119 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #775 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_117  #775 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_match_temp_118  #775 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_119  #775 (line in Coconut source)
                if not _coconut_match_kwargs:  #775 (line in Coconut source)
                    _coconut_match_check_19 = True  #775 (line in Coconut source)
            if _coconut_match_check_19:  #775 (line in Coconut source)
                d = _coconut_match_set_name_d  #775 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #775 (line in Coconut source)
                s = _coconut_match_set_name_s  #775 (line in Coconut source)
                if type_parts(typ)[0] is T.Union:  #775 (line in Coconut source)

                    return list(  #775 (line in Coconut source)
                        collectby(_coconut.operator.itemgetter((1)), [  #777 (line in Coconut source)
                            (x, t)  #778 (line in Coconut source)
                            for tp in type_parts(typ)[1]  #779 (line in Coconut source)
                            for x, t in _reads_as(d, tp, s)  #780 (line in Coconut source)
                            if safe_call(_convert, x, tp)]  #781 (line in Coconut source)
                        , reduce_func=lambda x, _: x).values())  #782 (line in Coconut source)
                else:  #775 (line in Coconut source)
                    _coconut_match_check_19 = False  #775 (line in Coconut source)

        if not _coconut_match_check_19:  #784 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #784 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("typ" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #784 (line in Coconut source)
                _coconut_match_temp_120 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ")  #784 (line in Coconut source)
                _coconut_match_temp_121 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #784 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_match_temp_120  #784 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_121  #784 (line in Coconut source)
                if not _coconut_match_kwargs:  #784 (line in Coconut source)
                    _coconut_match_check_19 = True  #784 (line in Coconut source)
            if _coconut_match_check_19:  #784 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #784 (line in Coconut source)
                s = _coconut_match_set_name_s  #784 (line in Coconut source)
                if type_parts(typ)[0] is tuple and len(type_parts(typ)[1]) > 1 and ... not in type_parts(typ)[1]:  #788 (line in Coconut source)

                    return [(xs, u)  #792 (line in Coconut source)
                        for xs, t in _read_parts(0, [  #793 (line in Coconut source)
                            (["," if i else "(",], tp) for i, tp in enumerate(type_parts(typ)[1])]  #794 (line in Coconut source)
                        , s)  #795 (line in Coconut source)
                        for u in _after([")",], t)]  #796 (line in Coconut source)
                else:  #788 (line in Coconut source)
                    _coconut_match_check_19 = False  #784 (line in Coconut source)

        if not _coconut_match_check_19:  #798 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #798 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("typ" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #798 (line in Coconut source)
                _coconut_match_temp_122 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #798 (line in Coconut source)
                _coconut_match_temp_123 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ")  #798 (line in Coconut source)
                _coconut_match_temp_124 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #798 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_122  #798 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_match_temp_123  #798 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_124  #798 (line in Coconut source)
                if not _coconut_match_kwargs:  #798 (line in Coconut source)
                    _coconut_match_check_19 = True  #798 (line in Coconut source)
            if _coconut_match_check_19:  #798 (line in Coconut source)
                d = _coconut_match_set_name_d  #798 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #798 (line in Coconut source)
                s = _coconut_match_set_name_s  #798 (line in Coconut source)
                if _is_kind(list, type_parts(typ)[0]) or type_parts(typ)[0] is tuple:  #802 (line in Coconut source)

                    return _coconut_tail_call_of(_read_typed_sequence)(d, list(type_parts(typ)[1])[0], s)  #804 (line in Coconut source)
                else:  #802 (line in Coconut source)
                    _coconut_match_check_19 = False  #798 (line in Coconut source)

        if not _coconut_match_check_19:  #805 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #805 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("typ" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #805 (line in Coconut source)
                _coconut_match_temp_125 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #805 (line in Coconut source)
                _coconut_match_temp_126 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ")  #805 (line in Coconut source)
                _coconut_match_temp_127 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #805 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_125  #805 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_match_temp_126  #805 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_127  #805 (line in Coconut source)
                if not _coconut_match_kwargs:  #805 (line in Coconut source)
                    _coconut_match_check_19 = True  #805 (line in Coconut source)
            if _coconut_match_check_19:  #805 (line in Coconut source)
                d = _coconut_match_set_name_d  #805 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #805 (line in Coconut source)
                s = _coconut_match_set_name_s  #805 (line in Coconut source)
                if _is_kind(type_parts(typ)[0], (_Mapping, _Set)) or (defines)(type_parts(typ)[0], "__fromList__"):  #809 (line in Coconut source)

                    _coconut_where_args_1 = type_parts(typ)[1]  #817 (line in Coconut source)
                    _coconut_where_item_0 = _coconut_where_args_1[0] if len(_coconut_where_args_1) == 1 else T.cast(T.Any, tuple)[_coconut_where_args_1]  #818 (line in Coconut source)
                    return [(_from_list(items), u)  #812 (line in Coconut source)
                        for t in _after(["fromList",], s)  #813 (line in Coconut source)
                        if d <= 10  #814 (line in Coconut source)
                        for items, u in _reads_as(11, T.List[_coconut_where_item_0], t)]  #815 (line in Coconut source)

                else:  #809 (line in Coconut source)
                    _coconut_match_check_19 = False  #805 (line in Coconut source)

        if not _coconut_match_check_19:  #819 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #819 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("typ" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #819 (line in Coconut source)
                _coconut_match_temp_128 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #819 (line in Coconut source)
                _coconut_match_temp_129 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ")  #819 (line in Coconut source)
                _coconut_match_temp_130 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #819 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_128  #819 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_match_temp_129  #819 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_130  #819 (line in Coconut source)
                if not _coconut_match_kwargs:  #819 (line in Coconut source)
                    _coconut_match_check_19 = True  #819 (line in Coconut source)
            if _coconut_match_check_19:  #819 (line in Coconut source)
                d = _coconut_match_set_name_d  #819 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #819 (line in Coconut source)
                s = _coconut_match_set_name_s  #819 (line in Coconut source)
                if _constructors(type_parts(typ)[0]):  #819 (line in Coconut source)

                    _coconut_where_origin_1, _coconut_where_args_2 = type_parts(typ)  #824 (line in Coconut source)
                    return [r  #820 (line in Coconut source)
                        for con in _constructors(_coconut_where_origin_1)  #821 (line in Coconut source)
                        for r in _read_typed_constructor(d, con, _types_of_fields(con, _coconut_where_args_2, _coconut_where_origin_1), s)]  #822 (line in Coconut source)

                else:  #819 (line in Coconut source)
                    _coconut_match_check_19 = False  #819 (line in Coconut source)

        if not _coconut_match_check_19:  #825 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #825 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("d" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #825 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_args[0]  #825 (line in Coconut source)
                _coconut_match_temp_131 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #825 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_131  #825 (line in Coconut source)
                if not _coconut_match_kwargs:  #825 (line in Coconut source)
                    _coconut_match_check_19 = True  #825 (line in Coconut source)
            if _coconut_match_check_19:  #825 (line in Coconut source)
                d = _coconut_match_set_name_d  #825 (line in Coconut source)
                s = _coconut_match_set_name_s  #825 (line in Coconut source)

                return _coconut_tail_call_of(_reads_prec)(d, s)  #825 (line in Coconut source)



        if _coconut_match_check_19 is False:  #772 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_inside', _coconut_match_args, _coconut_match_kwargs)  #772 (line in Coconut source)




if TYPE_CHECKING:  #828 (line in Coconut source)
    @_coconut_tco  #828 (line in Coconut source)
    def _reads_as(d: int, typ: T.Any, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #828 (line in Coconut source)
        """readsPrec, for a type that might have a Read instance, or others inside of it that do."""  #828 (line in Coconut source)

        _coconut_case_typ_13 = typ  #831 (line in Coconut source)
        if (defines)(unalias(_coconut_case_typ_13), "__readsPrec__"):  #831 (line in Coconut source)
            return method(unalias(_coconut_case_typ_13), "__readsPrec__")(d, s)  #832 (line in Coconut source)
        _coconut_case_typ_14 = _coconut_sentinel  #833 (line in Coconut source)
        if (defines)(type_parts(_coconut_case_typ_14)[0], "__readsAs__"):  #833 (line in Coconut source)
            _coconut_where_cls_0, _coconut_where_args_3 = type_parts(_coconut_case_typ_14)  #835 (line in Coconut source)
            return method(_coconut_where_cls_0, "__readsAs__")(*_coconut_where_args_3)(s)  #834 (line in Coconut source)

        _coconut_case_typ_15 = _coconut_sentinel  #836 (line in Coconut source)
        if _holds_readers(_coconut_case_typ_15, []):  #836 (line in Coconut source)
            return _read_inside(d, _coconut_case_typ_15, s) or [  #836 (line in Coconut source)
                (x, v)  #837 (line in Coconut source)
                for t in _after(["(",], s)  #838 (line in Coconut source)
                for x, u in _reads_as(0, _coconut_case_typ_15, t)  #839 (line in Coconut source)
                for v in _after([")",], u)]  #840 (line in Coconut source)
        return _reads_prec(d, s)  #842 (line in Coconut source)


else:  #828 (line in Coconut source)
    @_coconut_tco  #828 (line in Coconut source)
    @_coconut_match_params('0 d, typ, s', {"d": 'int', "typ": 'T.Any', "s": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #828 (line in Coconut source)
    def _reads_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #828 (line in Coconut source)
        """readsPrec, for a type that might have a Read instance, or others inside of it that do."""  #828 (line in Coconut source)

        _coconut_match_check_20 = False  # type: _coconut.bool  #828 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #828 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #828 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #828 (line in Coconut source)
        if not _coconut_match_check_20:  #831 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #831 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("typ" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #831 (line in Coconut source)
                _coconut_match_temp_132 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #831 (line in Coconut source)
                _coconut_match_temp_133 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ")  #831 (line in Coconut source)
                _coconut_match_temp_134 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #831 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_132  #831 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_match_temp_133  #831 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_134  #831 (line in Coconut source)
                if not _coconut_match_kwargs:  #831 (line in Coconut source)
                    _coconut_match_check_20 = True  #831 (line in Coconut source)
            if _coconut_match_check_20:  #831 (line in Coconut source)
                d = _coconut_match_set_name_d  #831 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #831 (line in Coconut source)
                s = _coconut_match_set_name_s  #831 (line in Coconut source)
                if (defines)(unalias(typ), "__readsPrec__"):  #831 (line in Coconut source)

                    return _coconut_tail_call_of(method(unalias(typ), "__readsPrec__"))(d, s)  #832 (line in Coconut source)
                else:  #831 (line in Coconut source)
                    _coconut_match_check_20 = False  #831 (line in Coconut source)

        if not _coconut_match_check_20:  #833 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #833 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("typ" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #833 (line in Coconut source)
                _coconut_match_temp_135 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ")  #833 (line in Coconut source)
                _coconut_match_temp_136 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #833 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_match_temp_135  #833 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_136  #833 (line in Coconut source)
                if not _coconut_match_kwargs:  #833 (line in Coconut source)
                    _coconut_match_check_20 = True  #833 (line in Coconut source)
            if _coconut_match_check_20:  #833 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #833 (line in Coconut source)
                s = _coconut_match_set_name_s  #833 (line in Coconut source)
                if (defines)(type_parts(typ)[0], "__readsAs__"):  #833 (line in Coconut source)

                    _coconut_where_cls_0, _coconut_where_args_3 = type_parts(typ)  #835 (line in Coconut source)
                    return _coconut_tail_call_of(method(_coconut_where_cls_0, "__readsAs__")(*_coconut_where_args_3))(s)  #834 (line in Coconut source)

                else:  #833 (line in Coconut source)
                    _coconut_match_check_20 = False  #833 (line in Coconut source)

        if not _coconut_match_check_20:  #836 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #836 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("typ" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #836 (line in Coconut source)
                _coconut_match_temp_137 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #836 (line in Coconut source)
                _coconut_match_temp_138 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ")  #836 (line in Coconut source)
                _coconut_match_temp_139 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #836 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_137  #836 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_match_temp_138  #836 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_139  #836 (line in Coconut source)
                if not _coconut_match_kwargs:  #836 (line in Coconut source)
                    _coconut_match_check_20 = True  #836 (line in Coconut source)
            if _coconut_match_check_20:  #836 (line in Coconut source)
                d = _coconut_match_set_name_d  #836 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #836 (line in Coconut source)
                s = _coconut_match_set_name_s  #836 (line in Coconut source)
                if _holds_readers(typ, []):  #836 (line in Coconut source)

                    return _read_inside(d, typ, s) or [  #836 (line in Coconut source)
                        (x, v)  #837 (line in Coconut source)
                        for t in _after(["(",], s)  #838 (line in Coconut source)
                        for x, u in _reads_as(0, typ, t)  #839 (line in Coconut source)
                        for v in _after([")",], u)]  #840 (line in Coconut source)
                else:  #836 (line in Coconut source)
                    _coconut_match_check_20 = False  #836 (line in Coconut source)

        if not _coconut_match_check_20:  #842 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #842 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("d" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #842 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_args[0]  #842 (line in Coconut source)
                _coconut_match_temp_140 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #842 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_140  #842 (line in Coconut source)
                if not _coconut_match_kwargs:  #842 (line in Coconut source)
                    _coconut_match_check_20 = True  #842 (line in Coconut source)
            if _coconut_match_check_20:  #842 (line in Coconut source)
                d = _coconut_match_set_name_d  #842 (line in Coconut source)
                s = _coconut_match_set_name_s  #842 (line in Coconut source)

                return _coconut_tail_call_of(_reads_prec)(d, s)  #842 (line in Coconut source)



        if _coconut_match_check_20 is False:  #828 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _reads_as', _coconut_match_args, _coconut_match_kwargs)  #828 (line in Coconut source)




if TYPE_CHECKING:  #845 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #845 (line in Coconut source)
    @_coconut.typing.overload  #845 (line in Coconut source)
    @_coconut_tco  #845 (line in Coconut source)
    def read(s: str) -> T.Any:  #845 (line in Coconut source)
        """
    read :: Read a => String -> a
    -- read(s) parses s as Haskell syntax (see Read); read(s, T) also
    --  checks that the result is a T, converting the numbers and containers
    --  in it if necessary (e.g. read("1", float) == 1.0, and read("Just [1]",
    --  Maybe[T.List[float]]) == Just([1.0])). A type can read itself, with a static
    --  method __readsPrec__(d, s) that's a ReadS, or with __readsAs__(*args),
    --  which gets the type's arguments, and gives a ReadS.
    """  #845 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #845 (line in Coconut source)
    @_coconut.typing.overload  #845 (line in Coconut source)
    @_coconut_tco  #845 (line in Coconut source)
    def read(s: str, typ: TypeForm[_coconut_typevar_A_2]) -> _coconut_typevar_A_2:  #845 (line in Coconut source)
        """
    read :: Read a => String -> a
    -- read(s) parses s as Haskell syntax (see Read); read(s, T) also
    --  checks that the result is a T, converting the numbers and containers
    --  in it if necessary (e.g. read("1", float) == 1.0, and read("Just [1]",
    --  Maybe[T.List[float]]) == Just([1.0])). A type can read itself, with a static
    --  method __readsPrec__(d, s) that's a ReadS, or with __readsAs__(*args),
    --  which gets the type's arguments, and gives a ReadS.
    """  #845 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #845 (line in Coconut source)
    @_coconut_tco  #845 (line in Coconut source)
    def read(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #845 (line in Coconut source)
        """
    read :: Read a => String -> a
    -- read(s) parses s as Haskell syntax (see Read); read(s, T) also
    --  checks that the result is a T, converting the numbers and containers
    --  in it if necessary (e.g. read("1", float) == 1.0, and read("Just [1]",
    --  Maybe[T.List[float]]) == Just([1.0])). A type can read itself, with a static
    --  method __readsPrec__(d, s) that's a ReadS, or with __readsAs__(*args),
    --  which gets the type's arguments, and gives a ReadS.
    """  #845 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #845 (line in Coconut source)
else:  #845 (line in Coconut source)
    @_coconut_tco  #845 (line in Coconut source)
    @_coconut_match_params('0 s, typ=None')  #845 (line in Coconut source)
    def read(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #845 (line in Coconut source)
        """
    read :: Read a => String -> a
    -- read(s) parses s as Haskell syntax (see Read); read(s, T) also
    --  checks that the result is a T, converting the numbers and containers
    --  in it if necessary (e.g. read("1", float) == 1.0, and read("Just [1]",
    --  Maybe[T.List[float]]) == Just([1.0])). A type can read itself, with a static
    --  method __readsPrec__(d, s) that's a ReadS, or with __readsAs__(*args),
    --  which gets the type's arguments, and gives a ReadS.
    """  #845 (line in Coconut source)

        _coconut_match_check_21 = False  # type: _coconut.bool  #845 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #845 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #845 (line in Coconut source)
        if not _coconut_match_check_21:  #857 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "typ" in _coconut_match_kwargs)):  #857 (line in Coconut source)
                _coconut_match_temp_141 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #857 (line in Coconut source)
                _coconut_match_temp_142 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ") if "typ" in _coconut_match_kwargs else _coconut_sentinel  #857 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_141  #857 (line in Coconut source)
                if _coconut_match_temp_142 is _coconut_sentinel:  #857 (line in Coconut source)
                    _coconut_match_temp_142 = None  #857 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_match_temp_142  #857 (line in Coconut source)
                if not _coconut_match_kwargs:  #857 (line in Coconut source)
                    _coconut_match_check_21 = True  #857 (line in Coconut source)
            if _coconut_match_check_21:  #857 (line in Coconut source)
                s = _coconut_match_set_name_s  #857 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #857 (line in Coconut source)

                _coconut_case_match_to_0 = [x for x, t in _reads_as(0, typ, s) if lex(t) == [("", ""),]]  #858 (line in Coconut source)
                _coconut_case_match_check_0 = False  # type: _coconut.bool  #859 (line in Coconut source)
                if TYPE_CHECKING:  #859 (line in Coconut source)
                    _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #859 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #859 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #859 (line in Coconut source)
                    x = _coconut_sentinel  #859 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #859 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_case_match_to_0[0]  #859 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #859 (line in Coconut source)
                if _coconut_case_match_check_0:  #859 (line in Coconut source)
                    x = _coconut_match_set_name_x  #859 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #859 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [x]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #859 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #859 (line in Coconut source)
                    return _coconut_tail_call_of(_convert)(x, typ)  #860 (line in Coconut source)
                if _coconut_case_match_check_0 is False:  #861 (line in Coconut source)
                    if TYPE_CHECKING:  #861 (line in Coconut source)
                        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #861 (line in Coconut source)
                        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #861 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #861 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #861 (line in Coconut source)
                    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #861 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case []\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #861 (line in Coconut source)
                    if _coconut_case_match_check_0 is True:  #861 (line in Coconut source)
                        raise ValueError("Prelude.read: no parse")  #862 (line in Coconut source)
                if _coconut_case_match_check_0 is False:  #863 (line in Coconut source)
                    if TYPE_CHECKING:  #863 (line in Coconut source)
                        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #863 (line in Coconut source)
                    several = _coconut_case_match_to_0  #863 (line in Coconut source)
                    return _coconut_tail_call_of(_only)([  #864 (line in Coconut source)
                            r.result  #866 (line in Coconut source)
                            for r in (safe_call(_convert, x, typ) for x in several)  #867 (line in Coconut source)
                            if r])  #868 (line in Coconut source)



        if _coconut_match_check_21 is False:  #845 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def read[A]', _coconut_match_args, _coconut_match_kwargs)  #845 (line in Coconut source)




@_coconut_tco  #873 (line in Coconut source)
def _only(xs: T.List[T.Any]) -> T.Any:  #873 (line in Coconut source)
    """The one of several parses that's of the type that was asked for."""  #874 (line in Coconut source)
    if len(xs) == 1:  #875 (line in Coconut source)
        return xs[0]  #875 (line in Coconut source)
    return _coconut_tail_call_of(_ambiguous)()  #875 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_only)  #873 (line in Coconut source)


__all__ = [  #878 (line in Coconut source)
    "Read",  #879 (line in Coconut source)
    "ReadS",  #880 (line in Coconut source)
    "lexDigits",  #881 (line in Coconut source)
    "readLitChar",  #882 (line in Coconut source)
    "lexLitChar",  #883 (line in Coconut source)
    "lex",  #884 (line in Coconut source)
    "readsPrec",  #885 (line in Coconut source)
    "reads",  #886 (line in Coconut source)
    "readParen",  #887 (line in Coconut source)
    "readList",  #888 (line in Coconut source)
    "read"]  #889 (line in Coconut source)
