#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xaaaa9091

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../prelude-source/base/read.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
The Read type class: parsing values from Haskell syntax.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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
from prelude.typevars import TypeForm  #10 (line in Coconut source)
from prelude.util import _constructors_named  #11 (line in Coconut source)
from prelude.util import field_types  #11 (line in Coconut source)
from prelude.util import readable_infix_constructors  #11 (line in Coconut source)
from prelude.util import type_parts  #11 (line in Coconut source)
from prelude.util import unalias  #11 (line in Coconut source)


class Read(T.Protocol):  #14 (line in Coconut source)
    """
    class Read a where
        readsPrec :: Int -> ReadS a
        readList :: ReadS [a]
    -- since Python can't dispatch on return types, read parses any Haskell
    --  syntax it knows: numbers, Chars and Strings (as strs), lists, tuples
    --  (with () as the empty tuple), Bools, Rationals ("n % d"), complex
    --  numbers ("re :+ im"), "fromList [...]" (as a dict or set), and the
    --  constructors of data types with deriving(Read), such as Maybe,
    --  Either, and Ordering (e.g. read("Just (-1)") == Just(-1)); read
    --  optionally takes the type to read, as in read("1", float) == 1.0
    """  #26 (line in Coconut source)


#: type ReadS a = String -> [(a, String)]
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #30 (line in Coconut source)
if TYPE_CHECKING:  #30 (line in Coconut source)
    ReadS = _coconut.TypeAliasType("ReadS", '_coconut.typing.Callable[[str], _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_0, str])]]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    ReadS = _coconut_type_alias('ReadS', '_coconut.typing.Callable[[str], _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_0, str])]]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #30 (line in Coconut source)



# Lexing:

_single_chars = ",;()[]{}_`"  #35 (line in Coconut source)
_symbol_chars = "!@#$%&*+./<=>?\\^|:-~"  #36 (line in Coconut source)


def _is_id_char(c: str) -> bool:  #39 (line in Coconut source)
    return c.isalnum() or c in "_'"  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_id_char)  #39 (line in Coconut source)


def _span(pred: _coconut.typing.Callable[[str], bool], s: str) -> (_coconut.typing.Tuple[str, str]):  #43 (line in Coconut source)
    _coconut_where_n_0 = (  #45 (line in Coconut source)
        (len)(  #49 (line in Coconut source)
        (tuple)(  #48 (line in Coconut source)
        (takewhile)(pred, s))))  #47 (line in Coconut source)


    return (s[:_coconut_where_n_0], s[_coconut_where_n_0:])  #44 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_span)  #43 (line in Coconut source)


def lexDigits(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #53 (line in Coconut source)
    """
    import Numeric
    lexDigits :: ReadS String
    """  #57 (line in Coconut source)
    _coconut_where_ds_0, _coconut_where_rest_0 = _span(((lambda _coconut_obj: _coconut_obj.isdigit()) if TYPE_CHECKING else _coconut.operator.methodcaller("isdigit")), s)  #59 (line in Coconut source)


    return [(_coconut_where_ds_0, _coconut_where_rest_0),] if _coconut_where_ds_0 else []  #58 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lexDigits)  #53 (line in Coconut source)


if TYPE_CHECKING:  #62 (line in Coconut source)
    def _lex_exp(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #62 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #62 (line in Coconut source)
else:  #62 (line in Coconut source)
    @_coconut_match_params('0 s', {"s": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'})  #62 (line in Coconut source)
    def _lex_exp(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #62 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #62 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #62 (line in Coconut source)

        if TYPE_CHECKING:  #62 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #62 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #62 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #62 (line in Coconut source)
        if not _coconut_match_check_0:  #64 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #64 (line in Coconut source)
            if TYPE_CHECKING:  #64 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #64 (line in Coconut source)
                s = _coconut_sentinel  #64 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #64 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #64 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_0  #64 (line in Coconut source)
                if not _coconut_match_kwargs:  #64 (line in Coconut source)
                    _coconut_match_check_0 = True  #64 (line in Coconut source)
            if _coconut_match_check_0:  #64 (line in Coconut source)
                s = _coconut_match_set_name_s  #64 (line in Coconut source)
                if s[:1] in ("e", "E"):  #64 (line in Coconut source)

                    signed = [(s[:2] + ds, u) for ds, u in lexDigits(s[2:])] if s[1:2] in ("+", "-") else []  #65 (line in Coconut source)
                    unsigned = [(s[0] + ds, u) for ds, u in lexDigits(s[1:])]  #66 (line in Coconut source)
                    return (signed + unsigned) or [("", s),]  #67 (line in Coconut source)
                else:  #64 (line in Coconut source)
                    _coconut_match_check_0 = False  #64 (line in Coconut source)

        if not _coconut_match_check_0:  #68 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #68 (line in Coconut source)
            if TYPE_CHECKING:  #68 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #68 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #68 (line in Coconut source)
                s = _coconut_sentinel  #68 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #68 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #68 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_1  #68 (line in Coconut source)
                if not _coconut_match_kwargs:  #68 (line in Coconut source)
                    _coconut_match_check_0 = True  #68 (line in Coconut source)
            if _coconut_match_check_0:  #68 (line in Coconut source)
                s = _coconut_match_set_name_s  #68 (line in Coconut source)

                return [("", s),]  #68 (line in Coconut source)



        if _coconut_match_check_0 is False:  #62 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _lex_exp:', _coconut_match_args, _coconut_match_kwargs)  #62 (line in Coconut source)




if TYPE_CHECKING:  #71 (line in Coconut source)
    @_coconut_tco  #71 (line in Coconut source)
    def _lex_frac_exp(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #71 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #71 (line in Coconut source)
else:  #71 (line in Coconut source)
    @_coconut_tco  #71 (line in Coconut source)
    @_coconut_match_params('0 s', {"s": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'})  #72 (line in Coconut source)
    def _lex_frac_exp(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #71 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #71 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #71 (line in Coconut source)

        if TYPE_CHECKING:  #71 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #71 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #71 (line in Coconut source)
        if not _coconut_match_check_1:  #73 (line in Coconut source)
            if TYPE_CHECKING:  #73 (line in Coconut source)
                _coconut_match_set_name_frac = _coconut_sentinel  #73 (line in Coconut source)
                frac = _coconut_sentinel  #73 (line in Coconut source)
            if _coconut_match_args_len == 1:  #73 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith(".")):  #73 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0][1:]  #73 (line in Coconut source)
                    _coconut_match_set_name_frac = _coconut_match_temp_2  #73 (line in Coconut source)
                    if not _coconut_match_kwargs:  #73 (line in Coconut source)
                        _coconut_match_check_1 = True  #73 (line in Coconut source)
            if _coconut_match_check_1:  #73 (line in Coconut source)
                frac = _coconut_match_set_name_frac  #73 (line in Coconut source)
                if frac[:1].isdigit():  #73 (line in Coconut source)

                    return [("." + ds + e, u) for ds, t in lexDigits(frac) for e, u in _lex_exp(t)]  #73 (line in Coconut source)
                else:  #73 (line in Coconut source)
                    _coconut_match_check_1 = False  #73 (line in Coconut source)

        if not _coconut_match_check_1:  #74 (line in Coconut source)
            if TYPE_CHECKING:  #74 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #74 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #74 (line in Coconut source)
                s = _coconut_sentinel  #74 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #74 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #74 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_3  #74 (line in Coconut source)
                if not _coconut_match_kwargs:  #74 (line in Coconut source)
                    _coconut_match_check_1 = True  #74 (line in Coconut source)
            if _coconut_match_check_1:  #74 (line in Coconut source)
                s = _coconut_match_set_name_s  #74 (line in Coconut source)

                return _coconut_tail_call_of(_lex_exp)(s)  #74 (line in Coconut source)



        if _coconut_match_check_1 is False:  #71 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _lex_frac_exp:', _coconut_match_args, _coconut_match_kwargs)  #71 (line in Coconut source)




_ascii_names: T.Tuple[str, ...] = (  #77 (line in Coconut source)
    "NUL", "SOH", "STX", "ETX", "EOT", "ENQ", "ACK", "BEL", "BS", "HT", "LF", "VT",  #78 (line in Coconut source)
    "FF", "CR", "SO", "SI", "DLE", "DC1", "DC2", "DC3", "DC4", "NAK", "SYN", "ETB",  #79 (line in Coconut source)
    "CAN", "EM", "SUB", "ESC", "FS", "GS", "RS", "US", "SP")  #80 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #77 (line in Coconut source)

#: the characters with ASCII control names (and SP and DEL)
_ascii_codes: T.Dict[str, str] = {**{name: chr(i) for i, name in enumerate(_ascii_names)}, "DEL": "\x7f"}  #84 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #84 (line in Coconut source)

#: longest first, so that SOH isn't read as SO followed by H
_ascii_by_length: T.List[str] = sorted(_ascii_codes, key=len, reverse=True)  #87 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #87 (line in Coconut source)

_simple_escapes: T.Dict[str, str] = {  #89 (line in Coconut source)
    "a": "\a",  #90 (line in Coconut source)
    "b": "\b",  #91 (line in Coconut source)
    "f": "\f",  #92 (line in Coconut source)
    "n": "\n",  #93 (line in Coconut source)
    "r": "\r",  #94 (line in Coconut source)
    "t": "\t",  #95 (line in Coconut source)
    "v": "\v",  #96 (line in Coconut source)
    "\\": "\\",  #97 (line in Coconut source)
    '"': '"',  #98 (line in Coconut source)
    "'": "'"}  #99 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #89 (line in Coconut source)


def _char_in_base(base: int, digits: str, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #103 (line in Coconut source)
    _coconut_where_ds_1, _coconut_where_rest_1 = _span(lambda c: c in digits, s)  #105 (line in Coconut source)


    return [(chr(int(_coconut_where_ds_1, base)), _coconut_where_rest_1),] if _coconut_where_ds_1 else []  #104 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_char_in_base)  #103 (line in Coconut source)


if TYPE_CHECKING:  #108 (line in Coconut source)
    @_coconut_tco  #108 (line in Coconut source)
    def readLitChar(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #108 (line in Coconut source)
        """
    import Data.Char
    readLitChar :: ReadS Char
    -- reads one (possibly escaped) character, as it would appear in a
    --  Haskell character or string literal
    """  #108 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #108 (line in Coconut source)
else:  #108 (line in Coconut source)
    @_coconut_tco  #108 (line in Coconut source)
    @_coconut_match_params('0 s', {"s": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'})  #114 (line in Coconut source)
    def readLitChar(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #108 (line in Coconut source)
        """
    import Data.Char
    readLitChar :: ReadS Char
    -- reads one (possibly escaped) character, as it would appear in a
    --  Haskell character or string literal
    """  #108 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #108 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #108 (line in Coconut source)

        if TYPE_CHECKING:  #108 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #108 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #108 (line in Coconut source)
        if not _coconut_match_check_2:  #116 (line in Coconut source)
            if _coconut_match_args_len == 1:  #116 (line in Coconut source)
                if _coconut_match_args[0] == "":  #116 (line in Coconut source)
                    if not _coconut_match_kwargs:  #116 (line in Coconut source)
                        _coconut_match_check_2 = True  #116 (line in Coconut source)
            if _coconut_match_check_2:  #116 (line in Coconut source)

                return []  #116 (line in Coconut source)

        if not _coconut_match_check_2:  #117 (line in Coconut source)
            if TYPE_CHECKING:  #117 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #117 (line in Coconut source)
                _coconut_match_set_name_esc = _coconut_sentinel  #117 (line in Coconut source)
                esc = _coconut_sentinel  #117 (line in Coconut source)
            if _coconut_match_args_len == 1:  #117 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("\\")):  #117 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0][1:]  #117 (line in Coconut source)
                    _coconut_match_set_name_esc = _coconut_match_temp_4  #117 (line in Coconut source)
                    if not _coconut_match_kwargs:  #117 (line in Coconut source)
                        _coconut_match_check_2 = True  #117 (line in Coconut source)
            if _coconut_match_check_2:  #117 (line in Coconut source)
                esc = _coconut_match_set_name_esc  #117 (line in Coconut source)
                if esc[:1] in _simple_escapes and esc[:1]:  #117 (line in Coconut source)

                    return [(_simple_escapes[esc[0]], esc[1:]),]  #117 (line in Coconut source)
                else:  #117 (line in Coconut source)
                    _coconut_match_check_2 = False  #117 (line in Coconut source)

        if not _coconut_match_check_2:  #118 (line in Coconut source)
            if TYPE_CHECKING:  #118 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #118 (line in Coconut source)
                _coconut_match_set_name_esc = _coconut_sentinel  #118 (line in Coconut source)
                esc = _coconut_sentinel  #118 (line in Coconut source)
            if _coconut_match_args_len == 1:  #118 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 2) and (_coconut_match_args[0].startswith("\\^")):  #118 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0][2:]  #118 (line in Coconut source)
                    _coconut_match_set_name_esc = _coconut_match_temp_5  #118 (line in Coconut source)
                    if not _coconut_match_kwargs:  #118 (line in Coconut source)
                        _coconut_match_check_2 = True  #118 (line in Coconut source)
            if _coconut_match_check_2:  #118 (line in Coconut source)
                esc = _coconut_match_set_name_esc  #118 (line in Coconut source)
                if esc[:1] and "@" <= esc[0] <= "_":  #118 (line in Coconut source)

                    return [(chr(ord(esc[0]) - 64), esc[1:]),]  #118 (line in Coconut source)
                else:  #118 (line in Coconut source)
                    _coconut_match_check_2 = False  #118 (line in Coconut source)

        if not _coconut_match_check_2:  #119 (line in Coconut source)
            if TYPE_CHECKING:  #119 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #119 (line in Coconut source)
                _coconut_match_set_name_esc = _coconut_sentinel  #119 (line in Coconut source)
                esc = _coconut_sentinel  #119 (line in Coconut source)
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
            if TYPE_CHECKING:  #120 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #120 (line in Coconut source)
                _coconut_match_set_name_esc = _coconut_sentinel  #120 (line in Coconut source)
                esc = _coconut_sentinel  #120 (line in Coconut source)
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
            if TYPE_CHECKING:  #121 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #121 (line in Coconut source)
                _coconut_match_set_name_esc = _coconut_sentinel  #121 (line in Coconut source)
                esc = _coconut_sentinel  #121 (line in Coconut source)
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
            if TYPE_CHECKING:  #122 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #122 (line in Coconut source)
                _coconut_match_set_name_esc = _coconut_sentinel  #122 (line in Coconut source)
                esc = _coconut_sentinel  #122 (line in Coconut source)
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
            if TYPE_CHECKING:  #125 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #125 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #125 (line in Coconut source)
                s = _coconut_sentinel  #125 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #125 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #125 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_10  #125 (line in Coconut source)
                if not _coconut_match_kwargs:  #125 (line in Coconut source)
                    _coconut_match_check_2 = True  #125 (line in Coconut source)
            if _coconut_match_check_2:  #125 (line in Coconut source)
                s = _coconut_match_set_name_s  #125 (line in Coconut source)

                return [(s[0], s[1:]),]  #125 (line in Coconut source)



        if _coconut_match_check_2 is False:  #108 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def readLitChar:', _coconut_match_args, _coconut_match_kwargs)  #108 (line in Coconut source)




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

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #137 (line in Coconut source)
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

            if TYPE_CHECKING:  #137 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #137 (line in Coconut source)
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
                if TYPE_CHECKING:  #141 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #141 (line in Coconut source)
                    _coconut_match_set_name_acc = _coconut_sentinel  #141 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #141 (line in Coconut source)
                    acc = _coconut_sentinel  #141 (line in Coconut source)
                    rest = _coconut_sentinel  #141 (line in Coconut source)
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
                if TYPE_CHECKING:  #142 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #142 (line in Coconut source)
                    _coconut_match_set_name_acc = _coconut_sentinel  #142 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #142 (line in Coconut source)
                    acc = _coconut_sentinel  #142 (line in Coconut source)
                    rest = _coconut_sentinel  #142 (line in Coconut source)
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
# a string gap: backslash, whitespace, backslash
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
                if TYPE_CHECKING:  #144 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #144 (line in Coconut source)
                    _coconut_match_set_name_acc = _coconut_sentinel  #144 (line in Coconut source)
                    _coconut_match_set_name_gap = _coconut_sentinel  #144 (line in Coconut source)
                    acc = _coconut_sentinel  #144 (line in Coconut source)
                    gap = _coconut_sentinel  #144 (line in Coconut source)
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
                if TYPE_CHECKING:  #147 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #147 (line in Coconut source)
                    _coconut_match_set_name_acc = _coconut_sentinel  #147 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #147 (line in Coconut source)
                    acc = _coconut_sentinel  #147 (line in Coconut source)
                    rest = _coconut_sentinel  #147 (line in Coconut source)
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
                if TYPE_CHECKING:  #150 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #150 (line in Coconut source)
                if _coconut_match_args_len == 2:  #150 (line in Coconut source)
                    if not _coconut_match_kwargs:  #150 (line in Coconut source)
                        _coconut_match_check_3 = True  #150 (line in Coconut source)
                if _coconut_match_check_3:  #150 (line in Coconut source)

                    return []  #150 (line in Coconut source)


#: the digits of each base that a number literal can be written in

            if _coconut_match_check_3 is False:  #137 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _read_string_body:', _coconut_match_args, _coconut_match_kwargs)  #137 (line in Coconut source)
            return None  #137 (line in Coconut source)

    _coconut_recursive_func_0 = _read_string_body  #137 (line in Coconut source)



_base_digits: T.Dict[str, str] = {"x": "0123456789abcdefABCDEF", "o": "01234567", "b": "01"}  #154 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #154 (line in Coconut source)


if TYPE_CHECKING:  #157 (line in Coconut source)
    @_coconut_tco  #157 (line in Coconut source)
    def lex(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #157 (line in Coconut source)
        """
    lex :: ReadS String
    -- lex reads a single Haskell token from the beginning of a string,
    --  skipping leading whitespace, as in the Haskell Report
    """  #157 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #157 (line in Coconut source)
else:  #157 (line in Coconut source)
    @_coconut_tco  #157 (line in Coconut source)
    @_coconut_match_params('0 s', {"s": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'})  #162 (line in Coconut source)
    def lex(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #157 (line in Coconut source)
        """
    lex :: ReadS String
    -- lex reads a single Haskell token from the beginning of a string,
    --  skipping leading whitespace, as in the Haskell Report
    """  #157 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #157 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #157 (line in Coconut source)
        while True:  #157 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #157 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #157 (line in Coconut source)

            if TYPE_CHECKING:  #157 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #157 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #157 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #157 (line in Coconut source)
            if not _coconut_match_check_4:  #164 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #164 (line in Coconut source)
                if TYPE_CHECKING:  #164 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_sentinel  #164 (line in Coconut source)
                    s = _coconut_sentinel  #164 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #164 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #164 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_16  #164 (line in Coconut source)
                    if not _coconut_match_kwargs:  #164 (line in Coconut source)
                        _coconut_match_check_4 = True  #164 (line in Coconut source)
                if _coconut_match_check_4:  #164 (line in Coconut source)
                    s = _coconut_match_set_name_s  #164 (line in Coconut source)
                    if s[:1].isspace():  #164 (line in Coconut source)

                        try:  #164 (line in Coconut source)
                            _coconut_tre_check_0 = lex is _coconut_recursive_func_1  #164 (line in Coconut source)
                        except _coconut.NameError:  #164 (line in Coconut source)
                            _coconut_tre_check_0 = False  #164 (line in Coconut source)
                        if _coconut_tre_check_0:  #164 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(s.lstrip())  #164 (line in Coconut source)
                            continue  #164 (line in Coconut source)
                        else:  #164 (line in Coconut source)
                            return _coconut_tail_call_of(lex)(s.lstrip())  #164 (line in Coconut source)

                    else:  #164 (line in Coconut source)
                        _coconut_match_check_4 = False  #164 (line in Coconut source)

            if not _coconut_match_check_4:  #165 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #165 (line in Coconut source)
                if TYPE_CHECKING:  #165 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #165 (line in Coconut source)
                if _coconut_match_args_len == 1:  #165 (line in Coconut source)
                    if _coconut_match_args[0] == "":  #165 (line in Coconut source)
                        if not _coconut_match_kwargs:  #165 (line in Coconut source)
                            _coconut_match_check_4 = True  #165 (line in Coconut source)
                if _coconut_match_check_4:  #165 (line in Coconut source)

                    return [("", ""),]  #165 (line in Coconut source)

            if not _coconut_match_check_4:  #166 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #166 (line in Coconut source)
                if TYPE_CHECKING:  #166 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #166 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #166 (line in Coconut source)
                    rest = _coconut_sentinel  #166 (line in Coconut source)
                if _coconut_match_args_len == 1:  #166 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("'")):  #166 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_args[0][1:]  #166 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_17  #166 (line in Coconut source)
                        if not _coconut_match_kwargs:  #166 (line in Coconut source)
                            _coconut_match_check_4 = True  #166 (line in Coconut source)
                if _coconut_match_check_4:  #166 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #166 (line in Coconut source)

                    return [("'" + ch + "'", t[1:])  #167 (line in Coconut source)
                        for ch, t in lexLitChar(rest)  #168 (line in Coconut source)
                        if ch != "'" and t[:1] == "'"]  #169 (line in Coconut source)

            if not _coconut_match_check_4:  #171 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #171 (line in Coconut source)
                if TYPE_CHECKING:  #171 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #171 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #171 (line in Coconut source)
                    rest = _coconut_sentinel  #171 (line in Coconut source)
                if _coconut_match_args_len == 1:  #171 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith('"')):  #171 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_args[0][1:]  #171 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_18  #171 (line in Coconut source)
                        if not _coconut_match_kwargs:  #171 (line in Coconut source)
                            _coconut_match_check_4 = True  #171 (line in Coconut source)
                if _coconut_match_check_4:  #171 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #171 (line in Coconut source)

                    return [('"' + rest[:len(rest) - len(t)], t) for _, t in _read_string_body((), rest)]  #171 (line in Coconut source)

            if not _coconut_match_check_4:  #172 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #172 (line in Coconut source)
                if TYPE_CHECKING:  #172 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #172 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_sentinel  #172 (line in Coconut source)
                    s = _coconut_sentinel  #172 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #172 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #172 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_19  #172 (line in Coconut source)
                    if not _coconut_match_kwargs:  #172 (line in Coconut source)
                        _coconut_match_check_4 = True  #172 (line in Coconut source)
                if _coconut_match_check_4:  #172 (line in Coconut source)
                    s = _coconut_match_set_name_s  #172 (line in Coconut source)
                    if s[0] in _single_chars:  #172 (line in Coconut source)

                        return [(s[0], s[1:]),]  #172 (line in Coconut source)
                    else:  #172 (line in Coconut source)
                        _coconut_match_check_4 = False  #172 (line in Coconut source)

            if not _coconut_match_check_4:  #173 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #173 (line in Coconut source)
                if TYPE_CHECKING:  #173 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #173 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_sentinel  #173 (line in Coconut source)
                    s = _coconut_sentinel  #173 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #173 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #173 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_20  #173 (line in Coconut source)
                    if not _coconut_match_kwargs:  #173 (line in Coconut source)
                        _coconut_match_check_4 = True  #173 (line in Coconut source)
                if _coconut_match_check_4:  #173 (line in Coconut source)
                    s = _coconut_match_set_name_s  #173 (line in Coconut source)
                    if s[0] in _symbol_chars:  #173 (line in Coconut source)

                        return [_span(lambda x: x in _symbol_chars, s),]  #173 (line in Coconut source)
                    else:  #173 (line in Coconut source)
                        _coconut_match_check_4 = False  #173 (line in Coconut source)

            if not _coconut_match_check_4:  #174 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #174 (line in Coconut source)
                if TYPE_CHECKING:  #174 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #174 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_sentinel  #174 (line in Coconut source)
                    s = _coconut_sentinel  #174 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #174 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #174 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_21  #174 (line in Coconut source)
                    if not _coconut_match_kwargs:  #174 (line in Coconut source)
                        _coconut_match_check_4 = True  #174 (line in Coconut source)
                if _coconut_match_check_4:  #174 (line in Coconut source)
                    s = _coconut_match_set_name_s  #174 (line in Coconut source)
                    if s[0].isalpha():  #174 (line in Coconut source)

                        return [_span(_is_id_char, s),]  #174 (line in Coconut source)
                    else:  #174 (line in Coconut source)
                        _coconut_match_check_4 = False  #174 (line in Coconut source)

            if not _coconut_match_check_4:  #175 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #175 (line in Coconut source)
                if TYPE_CHECKING:  #175 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #175 (line in Coconut source)
                    _coconut_match_set_name_based = _coconut_sentinel  #175 (line in Coconut source)
                    based = _coconut_sentinel  #175 (line in Coconut source)
                if _coconut_match_args_len == 1:  #175 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("0")):  #175 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_args[0][1:]  #175 (line in Coconut source)
                        _coconut_match_set_name_based = _coconut_match_temp_22  #175 (line in Coconut source)
                        if not _coconut_match_kwargs:  #175 (line in Coconut source)
                            _coconut_match_check_4 = True  #175 (line in Coconut source)
                if _coconut_match_check_4:  #175 (line in Coconut source)
                    based = _coconut_match_set_name_based  #175 (line in Coconut source)
                    if based[:1].lower() in _base_digits and based[1:2] and based[1] in _base_digits[based[0].lower()]:  #176 (line in Coconut source)

                        _coconut_where_ds_2, _coconut_where_rest_2 = _span(lambda x: x in _base_digits[based[0].lower()], based[1:])  #179 (line in Coconut source)
                        return [("0" + based[0] + _coconut_where_ds_2, _coconut_where_rest_2),]  #178 (line in Coconut source)

                    else:  #176 (line in Coconut source)
                        _coconut_match_check_4 = False  #175 (line in Coconut source)

            if not _coconut_match_check_4:  #180 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #180 (line in Coconut source)
                if TYPE_CHECKING:  #180 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #180 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_sentinel  #180 (line in Coconut source)
                    s = _coconut_sentinel  #180 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #180 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #180 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_23  #180 (line in Coconut source)
                    if not _coconut_match_kwargs:  #180 (line in Coconut source)
                        _coconut_match_check_4 = True  #180 (line in Coconut source)
                if _coconut_match_check_4:  #180 (line in Coconut source)
                    s = _coconut_match_set_name_s  #180 (line in Coconut source)
                    if s[0].isdigit():  #180 (line in Coconut source)

                        _coconut_where_ds_3, _coconut_where_t_0 = _span(((lambda _coconut_obj: _coconut_obj.isdigit()) if TYPE_CHECKING else _coconut.operator.methodcaller("isdigit")), s)  #182 (line in Coconut source)
                        return [(_coconut_where_ds_3 + fe, u) for fe, u in _lex_frac_exp(_coconut_where_t_0)]  #181 (line in Coconut source)

                    else:  #180 (line in Coconut source)
                        _coconut_match_check_4 = False  #180 (line in Coconut source)

            if not _coconut_match_check_4:  #183 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #183 (line in Coconut source)
                if TYPE_CHECKING:  #183 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #183 (line in Coconut source)
                if _coconut_match_args_len == 1:  #183 (line in Coconut source)
                    if not _coconut_match_kwargs:  #183 (line in Coconut source)
                        _coconut_match_check_4 = True  #183 (line in Coconut source)
                if _coconut_match_check_4:  #183 (line in Coconut source)

                    return []  #183 (line in Coconut source)


# Parsing:



            if _coconut_match_check_4 is False:  #157 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def lex:', _coconut_match_args, _coconut_match_kwargs)  #157 (line in Coconut source)
            return None  #157 (line in Coconut source)

    _coconut_recursive_func_1 = lex  #157 (line in Coconut source)



def _expect(token: str, s: str) -> _coconut.typing.Optional[str]:  #189 (line in Coconut source)
    """The rest of s after token, if token comes next."""  #190 (line in Coconut source)
    _coconut_match_to_0 = lex(s)  #191 (line in Coconut source)
    _coconut_match_check_5 = False  #191 (line in Coconut source)
    if TYPE_CHECKING:  #191 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #191 (line in Coconut source)
        rest = _coconut_sentinel  #191 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_to_0) == 1):  #191 (line in Coconut source)
        _coconut_match_temp_24 = _coconut_match_to_0[0]  #191 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_24) == 2) and (_coconut_match_temp_24[0] == token):  #191 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_24[1]  #191 (line in Coconut source)
            _coconut_match_check_5 = True  #191 (line in Coconut source)
    if _coconut_match_check_5:  #191 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #191 (line in Coconut source)
    if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)):  #191 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'match [(==token, rest)] in lex(s):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #191 (line in Coconut source)
    if _coconut_match_check_5:  #191 (line in Coconut source)
        return rest  #192 (line in Coconut source)
    return None  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expect)  #189 (line in Coconut source)


def _after(tokens: _coconut.typing.Iterable[str], s: str) -> _coconut.typing.Sequence[str]:  #196 (line in Coconut source)
    """The rest of s after tokens, if they come next (as a list of zero or one strs)."""  #197 (line in Coconut source)
    return reduce(lambda rests, token: [u for t in rests for u in (_expect(token, t),) if u is not None], tokens, [s,])  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after)  #196 (line in Coconut source)


if TYPE_CHECKING:  #201 (line in Coconut source)
    def _read_number_token(token: str) -> T.Any:  #201 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #201 (line in Coconut source)
else:  #201 (line in Coconut source)
    @_coconut_match_params('0 token', {"token": 'str', "return": 'T.Any'})  #201 (line in Coconut source)
    def _read_number_token(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #201 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #201 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #201 (line in Coconut source)

        if TYPE_CHECKING:  #201 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #201 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #201 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #201 (line in Coconut source)
        if not _coconut_match_check_6:  #203 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #203 (line in Coconut source)
            if TYPE_CHECKING:  #203 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_sentinel  #203 (line in Coconut source)
                token = _coconut_sentinel  #203 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("token" in _coconut_match_kwargs)):  #203 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("token")  #203 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_25  #203 (line in Coconut source)
                if not _coconut_match_kwargs:  #203 (line in Coconut source)
                    _coconut_match_check_6 = True  #203 (line in Coconut source)
            if _coconut_match_check_6:  #203 (line in Coconut source)
                token = _coconut_match_set_name_token  #203 (line in Coconut source)
                if token[:2].lower() in ("0x", "0o", "0b"):  #203 (line in Coconut source)

                    return int(token, 0)  #203 (line in Coconut source)
                else:  #203 (line in Coconut source)
                    _coconut_match_check_6 = False  #203 (line in Coconut source)

        if not _coconut_match_check_6:  #204 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #204 (line in Coconut source)
            if TYPE_CHECKING:  #204 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #204 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_sentinel  #204 (line in Coconut source)
                token = _coconut_sentinel  #204 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("token" in _coconut_match_kwargs)):  #204 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("token")  #204 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_26  #204 (line in Coconut source)
                if not _coconut_match_kwargs:  #204 (line in Coconut source)
                    _coconut_match_check_6 = True  #204 (line in Coconut source)
            if _coconut_match_check_6:  #204 (line in Coconut source)
                token = _coconut_match_set_name_token  #204 (line in Coconut source)
                if any((c in token for c in ".eE")):  #204 (line in Coconut source)

                    return float(token)  #204 (line in Coconut source)
                else:  #204 (line in Coconut source)
                    _coconut_match_check_6 = False  #204 (line in Coconut source)

        if not _coconut_match_check_6:  #205 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #205 (line in Coconut source)
            if TYPE_CHECKING:  #205 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #205 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_sentinel  #205 (line in Coconut source)
                token = _coconut_sentinel  #205 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("token" in _coconut_match_kwargs)):  #205 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("token")  #205 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_27  #205 (line in Coconut source)
                if not _coconut_match_kwargs:  #205 (line in Coconut source)
                    _coconut_match_check_6 = True  #205 (line in Coconut source)
            if _coconut_match_check_6:  #205 (line in Coconut source)
                token = _coconut_match_set_name_token  #205 (line in Coconut source)

                return int(token)  #205 (line in Coconut source)



        if _coconut_match_check_6 is False:  #201 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_number_token:', _coconut_match_args, _coconut_match_kwargs)  #201 (line in Coconut source)




if TYPE_CHECKING:  #208 (line in Coconut source)
    @_coconut_tco  #208 (line in Coconut source)
    def _read_items(close: str, states: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], str])], done: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]:  #208 (line in Coconut source)
        """
    Read the rest of comma-separated sequences up to close: states holds the
    partial parses (items so far, rest of the input), and done the complete
    ones. Tail-recursive, so long lists don't overflow the stack.
    """  #208 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #208 (line in Coconut source)
else:  #208 (line in Coconut source)
    @_coconut_tco  #208 (line in Coconut source)
    @_coconut_match_params('0 close, states, done', {"close": 'str', "states": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], str])]', "done": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]'})  #213 (line in Coconut source)
    def _read_items(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #208 (line in Coconut source)
        """
    Read the rest of comma-separated sequences up to close: states holds the
    partial parses (items so far, rest of the input), and done the complete
    ones. Tail-recursive, so long lists don't overflow the stack.
    """  #208 (line in Coconut source)
        def _coconut_mock_2(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #208 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #208 (line in Coconut source)
        while True:  #208 (line in Coconut source)

            _coconut_match_check_7 = False  # type: _coconut.bool  #208 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #208 (line in Coconut source)

            if TYPE_CHECKING:  #208 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #208 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #208 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #208 (line in Coconut source)
            if not _coconut_match_check_7:  #215 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #215 (line in Coconut source)
                if TYPE_CHECKING:  #215 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_sentinel  #215 (line in Coconut source)
                    done = _coconut_sentinel  #215 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #215 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[1]  #215 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #215 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list) or _coconut.isinstance(_coconut_match_temp_28, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_28) == 0):  #215 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_29  #215 (line in Coconut source)
                        if not _coconut_match_kwargs:  #215 (line in Coconut source)
                            _coconut_match_check_7 = True  #215 (line in Coconut source)
                if _coconut_match_check_7:  #215 (line in Coconut source)
                    done = _coconut_match_set_name_done  #215 (line in Coconut source)
                    if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_28, _coconut.str_like_types)):  #215 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _read_items:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #215 (line in Coconut source)

                    return done  #215 (line in Coconut source)

            if not _coconut_match_check_7:  #216 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #216 (line in Coconut source)
                if TYPE_CHECKING:  #216 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #216 (line in Coconut source)
                    _coconut_match_set_name_close = _coconut_sentinel  #216 (line in Coconut source)
                    _coconut_match_set_name_states = _coconut_sentinel  #216 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_sentinel  #216 (line in Coconut source)
                    close = _coconut_sentinel  #216 (line in Coconut source)
                    states = _coconut_sentinel  #216 (line in Coconut source)
                    done = _coconut_sentinel  #216 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("close" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("states" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #216 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("close")  #216 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("states")  #216 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #216 (line in Coconut source)
                    _coconut_match_set_name_close = _coconut_match_temp_30  #216 (line in Coconut source)
                    _coconut_match_set_name_states = _coconut_match_temp_31  #216 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_temp_32  #216 (line in Coconut source)
                    if not _coconut_match_kwargs:  #216 (line in Coconut source)
                        _coconut_match_check_7 = True  #216 (line in Coconut source)
                if _coconut_match_check_7:  #216 (line in Coconut source)
                    close = _coconut_match_set_name_close  #216 (line in Coconut source)
                    states = _coconut_match_set_name_states  #216 (line in Coconut source)
                    done = _coconut_match_set_name_done  #216 (line in Coconut source)

                    try:  #216 (line in Coconut source)
                        _coconut_tre_check_0 = _read_items is _coconut_recursive_func_2  #216 (line in Coconut source)
                    except _coconut.NameError:  #216 (line in Coconut source)
                        _coconut_tre_check_0 = False  #216 (line in Coconut source)
                    if _coconut_tre_check_0:  #216 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_2(close,  #216 (line in Coconut source)
                            [(acc + (x,), u) for acc, t in states for v in _after([",",], t) for x, u in readsPrec(0, v)],  #218 (line in Coconut source)
                            list(done) + [(list(acc), end) for acc, t in states for end in _after([close,], t)])  #219 (line in Coconut source)
                        continue  #216 (line in Coconut source)
                    else:  #216 (line in Coconut source)
                        return _coconut_tail_call_of(_read_items)(  #216 (line in Coconut source)
                            close,  #217 (line in Coconut source)
                            [(acc + (x,), u) for acc, t in states for v in _after([",",], t) for x, u in readsPrec(0, v)],  #218 (line in Coconut source)
                            list(done) + [(list(acc), end) for acc, t in states for end in _after([close,], t)])  #219 (line in Coconut source)




            if _coconut_match_check_7 is False:  #208 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _read_items:', _coconut_match_args, _coconut_match_kwargs)  #208 (line in Coconut source)
            return None  #208 (line in Coconut source)

    _coconut_recursive_func_2 = _read_items  #208 (line in Coconut source)



@_coconut_tco  #223 (line in Coconut source)
def _read_sequence(close: str, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]:  #223 (line in Coconut source)
    """Read a comma-separated sequence up to close (after the opening bracket)."""  #224 (line in Coconut source)
    if TYPE_CHECKING:  #225 (line in Coconut source)
        return [([], end) for end in _after([close,], s)] or _read_items(close, [((x,), t) for x, t in readsPrec(0, s)], [])  #225 (line in Coconut source)
    else:  #225 (line in Coconut source)
        _coconut_tail_operand_0 = [([], end) for end in _after([close,], s)]  #225 (line in Coconut source)
        if _coconut_tail_operand_0:  #225 (line in Coconut source)
            return _coconut_tail_operand_0  #225 (line in Coconut source)
        return _coconut_tail_call_of(_read_items)(close, [((x,), t) for x, t in readsPrec(0, s)], [])  #225 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_sequence)  #223 (line in Coconut source)


if TYPE_CHECKING:  #228 (line in Coconut source)
    def _read_constructor_args(con: T.Any, acc: T.Tuple[T.Any, ...], s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #228 (line in Coconut source)
        """Read the rest of a constructor's arguments (after the ones in acc)."""  #228 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #228 (line in Coconut source)
else:  #228 (line in Coconut source)
    @_coconut_match_params('0 con, acc, s', {"con": 'T.Any', "acc": 'T.Tuple[T.Any, ...]', "s": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #228 (line in Coconut source)
    def _read_constructor_args(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #228 (line in Coconut source)
        """Read the rest of a constructor's arguments (after the ones in acc)."""  #228 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #228 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #228 (line in Coconut source)

        if TYPE_CHECKING:  #228 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #228 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #228 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #228 (line in Coconut source)
        if not _coconut_match_check_8:  #231 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #231 (line in Coconut source)
            if TYPE_CHECKING:  #231 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_sentinel  #231 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #231 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #231 (line in Coconut source)
                con = _coconut_sentinel  #231 (line in Coconut source)
                acc = _coconut_sentinel  #231 (line in Coconut source)
                s = _coconut_sentinel  #231 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #231 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("con")  #231 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("acc")  #231 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #231 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_33  #231 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_34  #231 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_35  #231 (line in Coconut source)
                if not _coconut_match_kwargs:  #231 (line in Coconut source)
                    _coconut_match_check_8 = True  #231 (line in Coconut source)
            if _coconut_match_check_8:  #231 (line in Coconut source)
                con = _coconut_match_set_name_con  #231 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #231 (line in Coconut source)
                s = _coconut_match_set_name_s  #231 (line in Coconut source)
                if len(acc) == len(con._fields):  #231 (line in Coconut source)

                    return [(con(*acc), s),]  #231 (line in Coconut source)
                else:  #231 (line in Coconut source)
                    _coconut_match_check_8 = False  #231 (line in Coconut source)

        if not _coconut_match_check_8:  #232 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #232 (line in Coconut source)
            if TYPE_CHECKING:  #232 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #232 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_sentinel  #232 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #232 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #232 (line in Coconut source)
                con = _coconut_sentinel  #232 (line in Coconut source)
                acc = _coconut_sentinel  #232 (line in Coconut source)
                s = _coconut_sentinel  #232 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #232 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("con")  #232 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("acc")  #232 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #232 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_36  #232 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_37  #232 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_38  #232 (line in Coconut source)
                if not _coconut_match_kwargs:  #232 (line in Coconut source)
                    _coconut_match_check_8 = True  #232 (line in Coconut source)
            if _coconut_match_check_8:  #232 (line in Coconut source)
                con = _coconut_match_set_name_con  #232 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #232 (line in Coconut source)
                s = _coconut_match_set_name_s  #232 (line in Coconut source)

                return [r for x, t in readsPrec(11, s) for r in _read_constructor_args(con, acc + (x,), t)]  #232 (line in Coconut source)



        if _coconut_match_check_8 is False:  #228 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_constructor_args:', _coconut_match_args, _coconut_match_kwargs)  #228 (line in Coconut source)




if TYPE_CHECKING:  #235 (line in Coconut source)
    def _read_record(con: T.Any, acc: T.Tuple[T.Any, ...], s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #235 (line in Coconut source)
        """Read the rest of the {field = value, ...} part of record syntax (after the fields in acc)."""  #235 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #235 (line in Coconut source)
else:  #235 (line in Coconut source)
    @_coconut_match_params('0 con, acc, s', {"con": 'T.Any', "acc": 'T.Tuple[T.Any, ...]', "s": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #235 (line in Coconut source)
    def _read_record(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #235 (line in Coconut source)
        """Read the rest of the {field = value, ...} part of record syntax (after the fields in acc)."""  #235 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #235 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #235 (line in Coconut source)

        if TYPE_CHECKING:  #235 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #235 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #235 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #235 (line in Coconut source)
        if not _coconut_match_check_9:  #238 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #238 (line in Coconut source)
            if TYPE_CHECKING:  #238 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_sentinel  #238 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #238 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #238 (line in Coconut source)
                con = _coconut_sentinel  #238 (line in Coconut source)
                acc = _coconut_sentinel  #238 (line in Coconut source)
                s = _coconut_sentinel  #238 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #238 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("con")  #238 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("acc")  #238 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #238 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_39  #238 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_40  #238 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_41  #238 (line in Coconut source)
                if not _coconut_match_kwargs:  #238 (line in Coconut source)
                    _coconut_match_check_9 = True  #238 (line in Coconut source)
            if _coconut_match_check_9:  #238 (line in Coconut source)
                con = _coconut_match_set_name_con  #238 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #238 (line in Coconut source)
                s = _coconut_match_set_name_s  #238 (line in Coconut source)
                if len(acc) == len(con._fields):  #238 (line in Coconut source)

                    return [(con(*acc), t) for t in _after(["}",], s)]  #238 (line in Coconut source)
                else:  #238 (line in Coconut source)
                    _coconut_match_check_9 = False  #238 (line in Coconut source)

        if not _coconut_match_check_9:  #239 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #239 (line in Coconut source)
            if TYPE_CHECKING:  #239 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #239 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_sentinel  #239 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #239 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #239 (line in Coconut source)
                con = _coconut_sentinel  #239 (line in Coconut source)
                acc = _coconut_sentinel  #239 (line in Coconut source)
                s = _coconut_sentinel  #239 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #239 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("con")  #239 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("acc")  #239 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #239 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_42  #239 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_43  #239 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_44  #239 (line in Coconut source)
                if not _coconut_match_kwargs:  #239 (line in Coconut source)
                    _coconut_match_check_9 = True  #239 (line in Coconut source)
            if _coconut_match_check_9:  #239 (line in Coconut source)
                con = _coconut_match_set_name_con  #239 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #239 (line in Coconut source)
                s = _coconut_match_set_name_s  #239 (line in Coconut source)

                return [r  #240 (line in Coconut source)
                    for t in _after(["," if acc else "{", con._fields[len(acc)], "="], s)  #241 (line in Coconut source)
                    for x, u in readsPrec(0, t)  #242 (line in Coconut source)
                    for r in _read_record(con, acc + (x,), u)]  #243 (line in Coconut source)



        if _coconut_match_check_9 is False:  #235 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_record:', _coconut_match_args, _coconut_match_kwargs)  #235 (line in Coconut source)




if TYPE_CHECKING:  #247 (line in Coconut source)
    @_coconut_tco  #247 (line in Coconut source)
    def _read_constructor(d: int, con: T.Any, rest: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #247 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #247 (line in Coconut source)
else:  #247 (line in Coconut source)
    @_coconut_tco  #247 (line in Coconut source)
    @_coconut_match_params('0 d, con, rest', {"d": 'int', "con": 'T.Any', "rest": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #248 (line in Coconut source)
    def _read_constructor(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #247 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #247 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #247 (line in Coconut source)

        if TYPE_CHECKING:  #247 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #247 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #247 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #247 (line in Coconut source)
        if not _coconut_match_check_10:  #249 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #249 (line in Coconut source)
            if TYPE_CHECKING:  #249 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_sentinel  #249 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #249 (line in Coconut source)
                con = _coconut_sentinel  #249 (line in Coconut source)
                rest = _coconut_sentinel  #249 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #249 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("con")  #249 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #249 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_45  #249 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_46  #249 (line in Coconut source)
                if not _coconut_match_kwargs:  #249 (line in Coconut source)
                    _coconut_match_check_10 = True  #249 (line in Coconut source)
            if _coconut_match_check_10:  #249 (line in Coconut source)
                con = _coconut_match_set_name_con  #249 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #249 (line in Coconut source)
                if not con._fields:  #249 (line in Coconut source)

                    return [(con(), rest),]  #249 (line in Coconut source)
                else:  #249 (line in Coconut source)
                    _coconut_match_check_10 = False  #249 (line in Coconut source)

        if not _coconut_match_check_10:  #250 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #250 (line in Coconut source)
            if TYPE_CHECKING:  #250 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #250 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #250 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_sentinel  #250 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #250 (line in Coconut source)
                d = _coconut_sentinel  #250 (line in Coconut source)
                con = _coconut_sentinel  #250 (line in Coconut source)
                rest = _coconut_sentinel  #250 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #250 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #250 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("con")  #250 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #250 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_47  #250 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_48  #250 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_49  #250 (line in Coconut source)
                if not _coconut_match_kwargs:  #250 (line in Coconut source)
                    _coconut_match_check_10 = True  #250 (line in Coconut source)
            if _coconut_match_check_10:  #250 (line in Coconut source)
                d = _coconut_match_set_name_d  #250 (line in Coconut source)
                con = _coconut_match_set_name_con  #250 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #250 (line in Coconut source)
                if getattr(con, "__record_syntax__", False) and d <= 11:  #250 (line in Coconut source)

                    return _coconut_tail_call_of(_read_record)(con, (), rest)  #250 (line in Coconut source)
                else:  #250 (line in Coconut source)
                    _coconut_match_check_10 = False  #250 (line in Coconut source)

        if not _coconut_match_check_10:  #251 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #251 (line in Coconut source)
            if TYPE_CHECKING:  #251 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #251 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #251 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_sentinel  #251 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #251 (line in Coconut source)
                d = _coconut_sentinel  #251 (line in Coconut source)
                con = _coconut_sentinel  #251 (line in Coconut source)
                rest = _coconut_sentinel  #251 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #251 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #251 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("con")  #251 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #251 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_50  #251 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_51  #251 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_52  #251 (line in Coconut source)
                if not _coconut_match_kwargs:  #251 (line in Coconut source)
                    _coconut_match_check_10 = True  #251 (line in Coconut source)
            if _coconut_match_check_10:  #251 (line in Coconut source)
                d = _coconut_match_set_name_d  #251 (line in Coconut source)
                con = _coconut_match_set_name_con  #251 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #251 (line in Coconut source)
                if d <= 10:  #251 (line in Coconut source)

                    return _coconut_tail_call_of(_read_constructor_args)(con, (), rest)  #251 (line in Coconut source)
                else:  #251 (line in Coconut source)
                    _coconut_match_check_10 = False  #251 (line in Coconut source)

        if not _coconut_match_check_10:  #252 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #252 (line in Coconut source)
            if TYPE_CHECKING:  #252 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #252 (line in Coconut source)
            if _coconut_match_args_len == 3:  #252 (line in Coconut source)
                if not _coconut_match_kwargs:  #252 (line in Coconut source)
                    _coconut_match_check_10 = True  #252 (line in Coconut source)
            if _coconut_match_check_10:  #252 (line in Coconut source)

                return []  #252 (line in Coconut source)



        if _coconut_match_check_10 is False:  #247 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_constructor:', _coconut_match_args, _coconut_match_kwargs)  #247 (line in Coconut source)




if TYPE_CHECKING:  #255 (line in Coconut source)
    @_coconut_tco  #255 (line in Coconut source)
    def _read_token(d: int, token: str, rest: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #255 (line in Coconut source)
        """Read the value that starts with token (with rest after it) at precedence d."""  #255 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #255 (line in Coconut source)
else:  #255 (line in Coconut source)
    @_coconut_tco  #255 (line in Coconut source)
    @_coconut_match_params('0 d, token, rest', {"d": 'int', "token": 'str', "rest": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #256 (line in Coconut source)
    def _read_token(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #255 (line in Coconut source)
        """Read the value that starts with token (with rest after it) at precedence d."""  #255 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #255 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #255 (line in Coconut source)

        if TYPE_CHECKING:  #255 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #255 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #255 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #255 (line in Coconut source)
        if not _coconut_match_check_11:  #258 (line in Coconut source)
            if _coconut_match_args_len == 3:  #258 (line in Coconut source)
                if _coconut_match_args[1] == "":  #258 (line in Coconut source)
                    if not _coconut_match_kwargs:  #258 (line in Coconut source)
                        _coconut_match_check_11 = True  #258 (line in Coconut source)
            if _coconut_match_check_11:  #258 (line in Coconut source)

                return []  #258 (line in Coconut source)

        if not _coconut_match_check_11:  #259 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #259 (line in Coconut source)
            if TYPE_CHECKING:  #259 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #259 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #259 (line in Coconut source)
                rest = _coconut_sentinel  #259 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #259 (line in Coconut source)
                if _coconut_match_args[1] == "(":  #259 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #259 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_53  #259 (line in Coconut source)
                    if not _coconut_match_kwargs:  #259 (line in Coconut source)
                        _coconut_match_check_11 = True  #259 (line in Coconut source)
            if _coconut_match_check_11:  #259 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #259 (line in Coconut source)

                return [(items[0] if len(items) == 1 else tuple(items), t) for items, t in _read_sequence(")", rest)]  #260 (line in Coconut source)

        if not _coconut_match_check_11:  #262 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #262 (line in Coconut source)
            if TYPE_CHECKING:  #262 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #262 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #262 (line in Coconut source)
                rest = _coconut_sentinel  #262 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #262 (line in Coconut source)
                if _coconut_match_args[1] == "[":  #262 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #262 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_54  #262 (line in Coconut source)
                    if not _coconut_match_kwargs:  #262 (line in Coconut source)
                        _coconut_match_check_11 = True  #262 (line in Coconut source)
            if _coconut_match_check_11:  #262 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #262 (line in Coconut source)

                return _coconut_tail_call_of(_read_sequence)("]", rest)  #262 (line in Coconut source)

        if not _coconut_match_check_11:  #263 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #263 (line in Coconut source)
            if TYPE_CHECKING:  #263 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #263 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_sentinel  #263 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #263 (line in Coconut source)
                token = _coconut_sentinel  #263 (line in Coconut source)
                rest = _coconut_sentinel  #263 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("token" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #263 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("token")  #263 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #263 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_55  #263 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_56  #263 (line in Coconut source)
                if not _coconut_match_kwargs:  #263 (line in Coconut source)
                    _coconut_match_check_11 = True  #263 (line in Coconut source)
            if _coconut_match_check_11:  #263 (line in Coconut source)
                token = _coconut_match_set_name_token  #263 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #263 (line in Coconut source)
                if token[0].isdigit():  #263 (line in Coconut source)

                    return [(_read_number_token(token), rest),]  #263 (line in Coconut source)
                else:  #263 (line in Coconut source)
                    _coconut_match_check_11 = False  #263 (line in Coconut source)

        if not _coconut_match_check_11:  #264 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #264 (line in Coconut source)
            if TYPE_CHECKING:  #264 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #264 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #264 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #264 (line in Coconut source)
                d = _coconut_sentinel  #264 (line in Coconut source)
                rest = _coconut_sentinel  #264 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("d" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #264 (line in Coconut source)
                if _coconut_match_args[1] == "-":  #264 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #264 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #264 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_57  #264 (line in Coconut source)
                    if not _coconut_match_kwargs:  #264 (line in Coconut source)
                        _coconut_match_check_11 = True  #264 (line in Coconut source)
            if _coconut_match_check_11:  #264 (line in Coconut source)
                d = _coconut_match_set_name_d  #264 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #264 (line in Coconut source)
                if d <= 6:  #264 (line in Coconut source)

                    return [(-x, t) for x, t in _read_atom(7, rest) if (isinstance)(x, (int, float, _Fraction))]  #264 (line in Coconut source)
                else:  #264 (line in Coconut source)
                    _coconut_match_check_11 = False  #264 (line in Coconut source)

        if not _coconut_match_check_11:  #265 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #265 (line in Coconut source)
            if TYPE_CHECKING:  #265 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #265 (line in Coconut source)
                _coconut_match_set_name_body = _coconut_sentinel  #265 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #265 (line in Coconut source)
                body = _coconut_sentinel  #265 (line in Coconut source)
                rest = _coconut_sentinel  #265 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #265 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith('"')):  #265 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #265 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_args[1][1:]  #265 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_58  #265 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_59  #265 (line in Coconut source)
                    if not _coconut_match_kwargs:  #265 (line in Coconut source)
                        _coconut_match_check_11 = True  #265 (line in Coconut source)
            if _coconut_match_check_11:  #265 (line in Coconut source)
                body = _coconut_match_set_name_body  #265 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #265 (line in Coconut source)

                return [(val, rest) for val, _ in _read_string_body((), body)]  #265 (line in Coconut source)

        if not _coconut_match_check_11:  #266 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #266 (line in Coconut source)
            if TYPE_CHECKING:  #266 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #266 (line in Coconut source)
                _coconut_match_set_name_body = _coconut_sentinel  #266 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #266 (line in Coconut source)
                body = _coconut_sentinel  #266 (line in Coconut source)
                rest = _coconut_sentinel  #266 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #266 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith("'")):  #266 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #266 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_args[1][1:]  #266 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_60  #266 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_61  #266 (line in Coconut source)
                    if not _coconut_match_kwargs:  #266 (line in Coconut source)
                        _coconut_match_check_11 = True  #266 (line in Coconut source)
            if _coconut_match_check_11:  #266 (line in Coconut source)
                body = _coconut_match_set_name_body  #266 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #266 (line in Coconut source)

                return [(c, rest) for c, _ in readLitChar(body[:-1])]  #266 (line in Coconut source)

        if not _coconut_match_check_11:  #267 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #267 (line in Coconut source)
            if TYPE_CHECKING:  #267 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #267 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_sentinel  #267 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #267 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_sentinel  #267 (line in Coconut source)
                token = _coconut_sentinel  #267 (line in Coconut source)
                rest = _coconut_sentinel  #267 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("token" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #267 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("token")  #267 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #267 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_62  #267 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_63  #267 (line in Coconut source)
                if not _coconut_match_kwargs:  #267 (line in Coconut source)
                    _coconut_match_check_11 = True  #267 (line in Coconut source)
            if _coconut_match_check_11:  #267 (line in Coconut source)
                _coconut_match_check_11 = False  #267 (line in Coconut source)
                if not _coconut_match_check_11:  #267 (line in Coconut source)
                    if _coconut_match_temp_62 == "True":  #267 (line in Coconut source)
                        _coconut_match_check_11 = True  #267 (line in Coconut source)

                if not _coconut_match_check_11:  #267 (line in Coconut source)
                    if _coconut_match_temp_62 == "False":  #267 (line in Coconut source)
                        _coconut_match_check_11 = True  #267 (line in Coconut source)


            if _coconut_match_check_11:  #267 (line in Coconut source)
                token = _coconut_match_set_name_token  #267 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #267 (line in Coconut source)

                return [(token == "True", rest),]  #267 (line in Coconut source)

        if not _coconut_match_check_11:  #268 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #268 (line in Coconut source)
            if TYPE_CHECKING:  #268 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #268 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #268 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #268 (line in Coconut source)
                d = _coconut_sentinel  #268 (line in Coconut source)
                rest = _coconut_sentinel  #268 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("d" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #268 (line in Coconut source)
                if _coconut_match_args[1] == "fromList":  #268 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #268 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #268 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_64  #268 (line in Coconut source)
                    if not _coconut_match_kwargs:  #268 (line in Coconut source)
                        _coconut_match_check_11 = True  #268 (line in Coconut source)
            if _coconut_match_check_11:  #268 (line in Coconut source)
                d = _coconut_match_set_name_d  #268 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #268 (line in Coconut source)
                if d <= 10:  #268 (line in Coconut source)

                    return [(dict(items) if all(((isinstance)(i, tuple) and len(i) == 2 for i in items)) else set(items), t)  #269 (line in Coconut source)
                        for items, t in readsPrec(11, rest)  #270 (line in Coconut source)
                        if (isinstance)(items, list)]  #271 (line in Coconut source)
                else:  #268 (line in Coconut source)
                    _coconut_match_check_11 = False  #268 (line in Coconut source)

        if not _coconut_match_check_11:  #273 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #273 (line in Coconut source)
            if TYPE_CHECKING:  #273 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #273 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_sentinel  #273 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #273 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_sentinel  #273 (line in Coconut source)
                token = _coconut_sentinel  #273 (line in Coconut source)
                rest = _coconut_sentinel  #273 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("token" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #273 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("token")  #273 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #273 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_65  #273 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_66  #273 (line in Coconut source)
                if not _coconut_match_kwargs:  #273 (line in Coconut source)
                    _coconut_match_check_11 = True  #273 (line in Coconut source)
            if _coconut_match_check_11:  #273 (line in Coconut source)
                _coconut_match_check_11 = False  #273 (line in Coconut source)
                if not _coconut_match_check_11:  #273 (line in Coconut source)
                    if _coconut_match_temp_65 == "NaN":  #273 (line in Coconut source)
                        _coconut_match_check_11 = True  #273 (line in Coconut source)

                if not _coconut_match_check_11:  #273 (line in Coconut source)
                    if _coconut_match_temp_65 == "Infinity":  #273 (line in Coconut source)
                        _coconut_match_check_11 = True  #273 (line in Coconut source)


            if _coconut_match_check_11:  #273 (line in Coconut source)
                token = _coconut_match_set_name_token  #273 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #273 (line in Coconut source)

                return [(float(token.lower().replace("infinity", "inf")), rest),]  #273 (line in Coconut source)

        if not _coconut_match_check_11:  #274 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #274 (line in Coconut source)
            if TYPE_CHECKING:  #274 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #274 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #274 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_sentinel  #274 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #274 (line in Coconut source)
                d = _coconut_sentinel  #274 (line in Coconut source)
                token = _coconut_sentinel  #274 (line in Coconut source)
                rest = _coconut_sentinel  #274 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("token" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #274 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #274 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("token")  #274 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #274 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_67  #274 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_68  #274 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_69  #274 (line in Coconut source)
                if not _coconut_match_kwargs:  #274 (line in Coconut source)
                    _coconut_match_check_11 = True  #274 (line in Coconut source)
            if _coconut_match_check_11:  #274 (line in Coconut source)
                d = _coconut_match_set_name_d  #274 (line in Coconut source)
                token = _coconut_match_set_name_token  #274 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #274 (line in Coconut source)

                return next(filter(bool, (  #274 (line in Coconut source)
                    [r for con in cons for r in _read_constructor(d, con, rest)] for cons in _constructors_named(token))), [])  #275 (line in Coconut source)



        if _coconut_match_check_11 is False:  #255 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_token:', _coconut_match_args, _coconut_match_kwargs)  #255 (line in Coconut source)




def _read_atom(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #279 (line in Coconut source)
    return [r for token, rest in lex(s) for r in _read_token(d, token, rest)]  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_atom)  #279 (line in Coconut source)


if TYPE_CHECKING:  #283 (line in Coconut source)
    def _read_operators(d: int, x: T.Any, t: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #283 (line in Coconut source)
        """Read any operators (%, :+, and infix constructors) that follow x."""  #283 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #283 (line in Coconut source)
else:  #283 (line in Coconut source)
    @_coconut_match_params('0 d, x, t', {"d": 'int', "x": 'T.Any', "t": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #283 (line in Coconut source)
    def _read_operators(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #283 (line in Coconut source)
        """Read any operators (%, :+, and infix constructors) that follow x."""  #283 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #283 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #283 (line in Coconut source)

        if TYPE_CHECKING:  #283 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #283 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #283 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #283 (line in Coconut source)
        if not _coconut_match_check_12:  #286 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #286 (line in Coconut source)
            if TYPE_CHECKING:  #286 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #286 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #286 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #286 (line in Coconut source)
                d = _coconut_sentinel  #286 (line in Coconut source)
                x = _coconut_sentinel  #286 (line in Coconut source)
                t = _coconut_sentinel  #286 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("t" in _coconut_match_kwargs)):  #286 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #286 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #286 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t")  #286 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_70  #286 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_72  #286 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_71, int):  #286 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_71  #286 (line in Coconut source)
                    if not _coconut_match_kwargs:  #286 (line in Coconut source)
                        _coconut_match_check_12 = True  #286 (line in Coconut source)
            if _coconut_match_check_12:  #286 (line in Coconut source)
                d = _coconut_match_set_name_d  #286 (line in Coconut source)
                x = _coconut_match_set_name_x  #286 (line in Coconut source)
                t = _coconut_match_set_name_t  #286 (line in Coconut source)
                if d <= 7 and _after(["%",], t):  #286 (line in Coconut source)

                    return [(_Fraction(x, y), v) for u in _after(["%",], t) for y, v in _read_atom(8, u) if (isinstance)(y, int)]  #287 (line in Coconut source)
                else:  #286 (line in Coconut source)
                    _coconut_match_check_12 = False  #286 (line in Coconut source)

        if not _coconut_match_check_12:  #289 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #289 (line in Coconut source)
            if TYPE_CHECKING:  #289 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #289 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #289 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #289 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #289 (line in Coconut source)
                d = _coconut_sentinel  #289 (line in Coconut source)
                x = _coconut_sentinel  #289 (line in Coconut source)
                t = _coconut_sentinel  #289 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("t" in _coconut_match_kwargs)):  #289 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #289 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #289 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t")  #289 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_73  #289 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_75  #289 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_74, (int, float)):  #289 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_74  #289 (line in Coconut source)
                    if not _coconut_match_kwargs:  #289 (line in Coconut source)
                        _coconut_match_check_12 = True  #289 (line in Coconut source)
            if _coconut_match_check_12:  #289 (line in Coconut source)
                d = _coconut_match_set_name_d  #289 (line in Coconut source)
                x = _coconut_match_set_name_x  #289 (line in Coconut source)
                t = _coconut_match_set_name_t  #289 (line in Coconut source)
                if d <= 6 and _after([":+",], t):  #289 (line in Coconut source)

                    return [(complex(x, y), v) for u in _after([":+",], t) for y, v in readsPrec(7, u) if (isinstance)(y, (int, float))]  #290 (line in Coconut source)
                else:  #289 (line in Coconut source)
                    _coconut_match_check_12 = False  #289 (line in Coconut source)

        if not _coconut_match_check_12:  #292 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #292 (line in Coconut source)
            if TYPE_CHECKING:  #292 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #292 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #292 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #292 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #292 (line in Coconut source)
                d = _coconut_sentinel  #292 (line in Coconut source)
                x = _coconut_sentinel  #292 (line in Coconut source)
                t = _coconut_sentinel  #292 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("t" in _coconut_match_kwargs)):  #292 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #292 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #292 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t")  #292 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_76  #292 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_77  #292 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_78  #292 (line in Coconut source)
                if not _coconut_match_kwargs:  #292 (line in Coconut source)
                    _coconut_match_check_12 = True  #292 (line in Coconut source)
            if _coconut_match_check_12:  #292 (line in Coconut source)
                d = _coconut_match_set_name_d  #292 (line in Coconut source)
                x = _coconut_match_set_name_x  #292 (line in Coconut source)
                t = _coconut_match_set_name_t  #292 (line in Coconut source)

                return (next)((  #298 (line in Coconut source)
                    [(con(x, y), v) for u in after_op for y, v in readsPrec(prec + 1, u)]  #293 (line in Coconut source)
                    for op, (prec, con) in readable_infix_constructors.items()  #294 (line in Coconut source)
                    if d <= prec  #295 (line in Coconut source)
                    for after_op in (_after([op,], t),)  #296 (line in Coconut source)
                    if after_op), [(x, t),])  #297 (line in Coconut source)



        if _coconut_match_check_12 is False:  #283 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_operators:', _coconut_match_args, _coconut_match_kwargs)  #283 (line in Coconut source)




def readsPrec(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #301 (line in Coconut source)
    """
    readsPrec :: Read a => Int -> ReadS a
    -- d is the operator precedence of the enclosing context (0-11)
    """  #305 (line in Coconut source)
    return (  #306 (line in Coconut source)
        [r for x, t in _read_atom(d, s) for r in _read_operators(d, x, t)]  #307 (line in Coconut source)
        or [(x, v) for t in _after(["(",], s) for x, u in readsPrec(0, t) for v in _after([")",], u)])  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readsPrec)  #301 (line in Coconut source)


@_coconut_tco  #312 (line in Coconut source)
def reads(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #312 (line in Coconut source)
    """
    reads :: Read a => ReadS a
    """  #315 (line in Coconut source)
    return _coconut_tail_call_of(readsPrec)(0, s)  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reads)  #312 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #319 (line in Coconut source)

def readParen(mandatory: bool, g: ReadS[_coconut_typevar_A_1]) -> ReadS[_coconut_typevar_A_1]:  #319 (line in Coconut source)
    """
    readParen :: Bool -> ReadS a -> ReadS a
    -- readParen(True, g) reads what g reads inside of mandatory parentheses,
    --  and readParen(False, g) inside of optional ones
    """  #324 (line in Coconut source)

    def optional(r: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_1, str])]:  #326 (line in Coconut source)
        return list(g(r)) + list(mandatory_(r))  #327 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(optional, None, lambda: {"str": lambda: str, "_coconut": lambda: _coconut, "_coconut_typevar_A_1": lambda: _coconut_typevar_A_1})  #326 (line in Coconut source)


    def mandatory_(r: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_1, str])]:  #329 (line in Coconut source)
        return [(x, v) for s in _after(["(",], r) for x, t in optional(s) for v in _after([")",], t)]  #330 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(mandatory_, None, lambda: {"str": lambda: str, "_coconut": lambda: _coconut, "_coconut_typevar_A_1": lambda: _coconut_typevar_A_1})  #329 (line in Coconut source)


    return mandatory_ if mandatory else optional  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readParen)  #319 (line in Coconut source)


def readList(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]:  #335 (line in Coconut source)
    """
    readList :: Read a => ReadS [a]
    """  #338 (line in Coconut source)
    return [r for r in reads(s) if (isinstance)(r[0], list)]  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readList)  #335 (line in Coconut source)


def _mismatch(x: T.Any, typ: T.Any) -> T.Never:  #342 (line in Coconut source)
    raise ValueError(f"Prelude.read: no parse (expected {getattr(typ, '__name__', typ)} but got {x!r})")  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mismatch)  #342 (line in Coconut source)


@_coconut_tco  #346 (line in Coconut source)
def _convert(x: T.Any, typ: T.Any) -> T.Any:  #346 (line in Coconut source)
    """What was read as x, as a typ."""  #347 (line in Coconut source)
    if typ is None:  #348 (line in Coconut source)
        return x  #349 (line in Coconut source)
    origin, args = type_parts(typ)  #350 (line in Coconut source)
    return _coconut_tail_call_of(_convert_to)(x, origin, args, typ)  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_convert)  #346 (line in Coconut source)


def _is_kind(origin: T.Any, kinds: T.Any) -> bool:  #354 (line in Coconut source)
    return (isinstance)(origin, type) and (issubclass)(origin, kinds)  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_kind)  #354 (line in Coconut source)


if TYPE_CHECKING:  #358 (line in Coconut source)
    @_coconut_tco  #358 (line in Coconut source)
    def _convert_to(x: T.Any, origin: T.Any, args: T.Tuple[T.Any, ...], typ: T.Any) -> T.Any:  #358 (line in Coconut source)
        """_convert, for a type with this origin and these arguments."""  #358 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #358 (line in Coconut source)
else:  #358 (line in Coconut source)
    @_coconut_tco  #358 (line in Coconut source)
    @_coconut_match_params('0 x, origin, args, typ', {"x": 'T.Any', "origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "typ": 'T.Any', "return": 'T.Any'})  #359 (line in Coconut source)
    def _convert_to(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #358 (line in Coconut source)
        """_convert, for a type with this origin and these arguments."""  #358 (line in Coconut source)
        def _coconut_mock_3(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #358 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #358 (line in Coconut source)
        while True:  #358 (line in Coconut source)

            _coconut_match_check_13 = False  # type: _coconut.bool  #358 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #358 (line in Coconut source)

            if TYPE_CHECKING:  #358 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #358 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #358 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #358 (line in Coconut source)
            if not _coconut_match_check_13:  #361 (line in Coconut source)
                if TYPE_CHECKING:  #361 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #361 (line in Coconut source)
                    x = _coconut_sentinel  #361 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs):  #361 (line in Coconut source)
                    if _coconut_match_args[1] == T.Any:  #361 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[0]  #361 (line in Coconut source)
                        if not _coconut_match_kwargs:  #361 (line in Coconut source)
                            _coconut_match_check_13 = True  #361 (line in Coconut source)
                if _coconut_match_check_13:  #361 (line in Coconut source)
                    x = _coconut_match_set_name_x  #361 (line in Coconut source)
# (going through repr takes a float as the number that was written)
                    return x  #361 (line in Coconut source)


            if not _coconut_match_check_13:  #363 (line in Coconut source)
                if TYPE_CHECKING:  #363 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #363 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #363 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_sentinel  #363 (line in Coconut source)
                    x = _coconut_sentinel  #363 (line in Coconut source)
                    origin = _coconut_sentinel  #363 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #363 (line in Coconut source)
                    if (isinstance)(_coconut_match_args[0], (int, float)):  #363 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[0]  #363 (line in Coconut source)
                        _coconut_match_set_name_origin = _coconut_match_args[1]  #363 (line in Coconut source)
                        if not _coconut_match_kwargs:  #363 (line in Coconut source)
                            _coconut_match_check_13 = True  #363 (line in Coconut source)
                if _coconut_match_check_13:  #363 (line in Coconut source)
                    x = _coconut_match_set_name_x  #363 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #363 (line in Coconut source)
                    if (defines)(origin, "__fromRational__"):  #363 (line in Coconut source)

                        return _coconut_tail_call_of(method(origin, "__fromRational__"))(_Fraction(repr(x)))  #364 (line in Coconut source)
                    else:  #363 (line in Coconut source)
                        _coconut_match_check_13 = False  #363 (line in Coconut source)

            if not _coconut_match_check_13:  #365 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #365 (line in Coconut source)
                if TYPE_CHECKING:  #365 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #365 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #365 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_sentinel  #365 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_sentinel  #365 (line in Coconut source)
                    x = _coconut_sentinel  #365 (line in Coconut source)
                    args = _coconut_sentinel  #365 (line in Coconut source)
                    typ = _coconut_sentinel  #365 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("x" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("typ" in _coconut_match_kwargs)):  #365 (line in Coconut source)
                    if _coconut_match_args[1] == T.Union:  #365 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[0]  #365 (line in Coconut source)
                        _coconut_match_temp_79 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #365 (line in Coconut source)
                        _coconut_match_temp_80 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("typ")  #365 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_79  #365 (line in Coconut source)
                        _coconut_match_set_name_typ = _coconut_match_temp_80  #365 (line in Coconut source)
                        if not _coconut_match_kwargs:  #365 (line in Coconut source)
                            _coconut_match_check_13 = True  #365 (line in Coconut source)
                if _coconut_match_check_13:  #365 (line in Coconut source)
                    x = _coconut_match_set_name_x  #365 (line in Coconut source)
                    args = _coconut_match_set_name_args  #365 (line in Coconut source)
                    typ = _coconut_match_set_name_typ  #365 (line in Coconut source)

                    return _coconut_tail_call_of(_convert_to_any)(x, args, typ)  #365 (line in Coconut source)

            if not _coconut_match_check_13:  #366 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #366 (line in Coconut source)
                if TYPE_CHECKING:  #366 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #366 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #366 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_sentinel  #366 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_sentinel  #366 (line in Coconut source)
                    x = _coconut_sentinel  #366 (line in Coconut source)
                    origin = _coconut_sentinel  #366 (line in Coconut source)
                    typ = _coconut_sentinel  #366 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("typ" in _coconut_match_kwargs)):  #366 (line in Coconut source)
                    if (isinstance)(_coconut_match_args[0], bool):  #366 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[0]  #366 (line in Coconut source)
                        _coconut_match_set_name_origin = _coconut_match_args[1]  #366 (line in Coconut source)
                        _coconut_match_temp_81 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("typ")  #366 (line in Coconut source)
                        _coconut_match_set_name_typ = _coconut_match_temp_81  #366 (line in Coconut source)
                        if not _coconut_match_kwargs:  #366 (line in Coconut source)
                            _coconut_match_check_13 = True  #366 (line in Coconut source)
                if _coconut_match_check_13:  #366 (line in Coconut source)
                    x = _coconut_match_set_name_x  #366 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #366 (line in Coconut source)
                    typ = _coconut_match_set_name_typ  #366 (line in Coconut source)
                    if origin in (int, float, complex):  #366 (line in Coconut source)

                        return _coconut_tail_call_of(_mismatch)(x, typ)  #366 (line in Coconut source)
                    else:  #366 (line in Coconut source)
                        _coconut_match_check_13 = False  #366 (line in Coconut source)

            if not _coconut_match_check_13:  #367 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #367 (line in Coconut source)
                if TYPE_CHECKING:  #367 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #367 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #367 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_sentinel  #367 (line in Coconut source)
                    x = _coconut_sentinel  #367 (line in Coconut source)
                    origin = _coconut_sentinel  #367 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #367 (line in Coconut source)
                    if (isinstance)(_coconut_match_args[0], int):  #367 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[0]  #367 (line in Coconut source)
                        _coconut_match_set_name_origin = _coconut_match_args[1]  #367 (line in Coconut source)
                        if not _coconut_match_kwargs:  #367 (line in Coconut source)
                            _coconut_match_check_13 = True  #367 (line in Coconut source)
                if _coconut_match_check_13:  #367 (line in Coconut source)
                    x = _coconut_match_set_name_x  #367 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #367 (line in Coconut source)
                    if _is_kind(origin, (float, _Fraction)):  #367 (line in Coconut source)

                        return _coconut_tail_call_of(origin)(x)  #367 (line in Coconut source)
                    else:  #367 (line in Coconut source)
                        _coconut_match_check_13 = False  #367 (line in Coconut source)

            if not _coconut_match_check_13:  #368 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #368 (line in Coconut source)
                if TYPE_CHECKING:  #368 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #368 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #368 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_sentinel  #368 (line in Coconut source)
                    x = _coconut_sentinel  #368 (line in Coconut source)
                    origin = _coconut_sentinel  #368 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #368 (line in Coconut source)
                    if (isinstance)(_coconut_match_args[0], (int, float)):  #368 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[0]  #368 (line in Coconut source)
                        _coconut_match_set_name_origin = _coconut_match_args[1]  #368 (line in Coconut source)
                        if not _coconut_match_kwargs:  #368 (line in Coconut source)
                            _coconut_match_check_13 = True  #368 (line in Coconut source)
                if _coconut_match_check_13:  #368 (line in Coconut source)
                    x = _coconut_match_set_name_x  #368 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #368 (line in Coconut source)
                    if _is_kind(origin, complex):  #368 (line in Coconut source)
# Python has several types for what Haskell would write as a list
                        return _coconut_tail_call_of(complex)(x)  #368 (line in Coconut source)

                    else:  #368 (line in Coconut source)
                        _coconut_match_check_13 = False  #368 (line in Coconut source)

            if not _coconut_match_check_13:  #370 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #370 (line in Coconut source)
                if TYPE_CHECKING:  #370 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #370 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #370 (line in Coconut source)
                    _coconut_match_set_name_elem = _coconut_sentinel  #370 (line in Coconut source)
                    x = _coconut_sentinel  #370 (line in Coconut source)
                    elem = _coconut_sentinel  #370 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs):  #370 (line in Coconut source)
                    if ((isinstance)(_coconut_match_args[0], list)) and (_coconut_match_args[1] == tuple):  #370 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[0]  #370 (line in Coconut source)
                        _coconut_match_temp_82 = _coconut_match_args[2]  #370 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_82, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_82, _coconut.list) or _coconut.isinstance(_coconut_match_temp_82, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_82) == 2):  #370 (line in Coconut source)
                            _coconut_match_set_name_elem = _coconut_match_temp_82[0]  #370 (line in Coconut source)
                            if _coconut_match_temp_82[1] == ...:  #370 (line in Coconut source)
                                if not _coconut_match_kwargs:  #370 (line in Coconut source)
                                    _coconut_match_check_13 = True  #370 (line in Coconut source)
                if _coconut_match_check_13:  #370 (line in Coconut source)
                    x = _coconut_match_set_name_x  #370 (line in Coconut source)
                    elem = _coconut_match_set_name_elem  #370 (line in Coconut source)
                    if _coconut_match_check_13 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_82, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_82, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_82, _coconut.str_like_types)):  #370 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _convert_to:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #370 (line in Coconut source)

                    return tuple((_convert(y, elem) for y in x))  #370 (line in Coconut source)

            if not _coconut_match_check_13:  #371 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #371 (line in Coconut source)
                if TYPE_CHECKING:  #371 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #371 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #371 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_sentinel  #371 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_sentinel  #371 (line in Coconut source)
                    x = _coconut_sentinel  #371 (line in Coconut source)
                    args = _coconut_sentinel  #371 (line in Coconut source)
                    typ = _coconut_sentinel  #371 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("x" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("typ" in _coconut_match_kwargs)):  #371 (line in Coconut source)
                    if _coconut_match_args[1] == tuple:  #371 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[0]  #371 (line in Coconut source)
                        _coconut_match_temp_83 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #371 (line in Coconut source)
                        _coconut_match_temp_84 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("typ")  #371 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_83  #371 (line in Coconut source)
                        _coconut_match_set_name_typ = _coconut_match_temp_84  #371 (line in Coconut source)
                        if not _coconut_match_kwargs:  #371 (line in Coconut source)
                            _coconut_match_check_13 = True  #371 (line in Coconut source)
                if _coconut_match_check_13:  #371 (line in Coconut source)
                    x = _coconut_match_set_name_x  #371 (line in Coconut source)
                    args = _coconut_match_set_name_args  #371 (line in Coconut source)
                    typ = _coconut_match_set_name_typ  #371 (line in Coconut source)
                    if type(x) is tuple and args and args[-1] is not ...:  #371 (line in Coconut source)

                        if len(x) == len(args):  #372 (line in Coconut source)
                            return tuple(map(_convert, x, args))  #372 (line in Coconut source)
                        return _coconut_tail_call_of(_mismatch)(x, typ)  #372 (line in Coconut source)
                    else:  #371 (line in Coconut source)
                        _coconut_match_check_13 = False  #371 (line in Coconut source)

            if not _coconut_match_check_13:  #373 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #373 (line in Coconut source)
                if TYPE_CHECKING:  #373 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #373 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #373 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_sentinel  #373 (line in Coconut source)
                    _coconut_match_set_name_elem = _coconut_sentinel  #373 (line in Coconut source)
                    x = _coconut_sentinel  #373 (line in Coconut source)
                    origin = _coconut_sentinel  #373 (line in Coconut source)
                    elem = _coconut_sentinel  #373 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #373 (line in Coconut source)
                    if (isinstance)(_coconut_match_args[0], list):  #373 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[0]  #373 (line in Coconut source)
                        _coconut_match_set_name_origin = _coconut_match_args[1]  #373 (line in Coconut source)
                        _coconut_match_temp_85 = _coconut_match_args[2]  #373 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_85, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_85, _coconut.list) or _coconut.isinstance(_coconut_match_temp_85, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_85) == 1):  #373 (line in Coconut source)
                            _coconut_match_set_name_elem = _coconut_match_temp_85[0]  #373 (line in Coconut source)
                            if not _coconut_match_kwargs:  #373 (line in Coconut source)
                                _coconut_match_check_13 = True  #373 (line in Coconut source)
                if _coconut_match_check_13:  #373 (line in Coconut source)
                    x = _coconut_match_set_name_x  #373 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #373 (line in Coconut source)
                    elem = _coconut_match_set_name_elem  #373 (line in Coconut source)
                    if _is_kind(list, origin):  #373 (line in Coconut source)
                        if _coconut_match_check_13 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_85, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_85, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_85, _coconut.str_like_types)):  #373 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _convert_to:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #373 (line in Coconut source)
# (the items of a set of pairs look like those of a dict)
                        return [_convert(y, elem) for y in x]  #373 (line in Coconut source)

                    else:  #373 (line in Coconut source)
                        _coconut_match_check_13 = False  #373 (line in Coconut source)

            if not _coconut_match_check_13:  #375 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #375 (line in Coconut source)
                if TYPE_CHECKING:  #375 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #375 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #375 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_sentinel  #375 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_sentinel  #375 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_sentinel  #375 (line in Coconut source)
                    x = _coconut_sentinel  #375 (line in Coconut source)
                    origin = _coconut_sentinel  #375 (line in Coconut source)
                    args = _coconut_sentinel  #375 (line in Coconut source)
                    typ = _coconut_sentinel  #375 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("typ" in _coconut_match_kwargs)):  #375 (line in Coconut source)
                    _coconut_match_temp_86 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #375 (line in Coconut source)
                    _coconut_match_temp_87 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #375 (line in Coconut source)
                    _coconut_match_temp_88 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #375 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("typ")  #375 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_86, dict):  #375 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_86  #375 (line in Coconut source)
                        _coconut_match_set_name_origin = _coconut_match_temp_87  #375 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_88  #375 (line in Coconut source)
                        _coconut_match_set_name_typ = _coconut_match_temp_89  #375 (line in Coconut source)
                        if not _coconut_match_kwargs:  #375 (line in Coconut source)
                            _coconut_match_check_13 = True  #375 (line in Coconut source)
                if _coconut_match_check_13:  #375 (line in Coconut source)
                    x = _coconut_match_set_name_x  #375 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #375 (line in Coconut source)
                    args = _coconut_match_set_name_args  #375 (line in Coconut source)
                    typ = _coconut_match_set_name_typ  #375 (line in Coconut source)
                    if _is_kind(origin, _Set):  #375 (line in Coconut source)

                        try:  #376 (line in Coconut source)
                            _coconut_tre_check_0 = _convert_to is _coconut_recursive_func_3  #376 (line in Coconut source)
                        except _coconut.NameError:  #376 (line in Coconut source)
                            _coconut_tre_check_0 = False  #376 (line in Coconut source)
                        if _coconut_tre_check_0:  #376 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_3(set(x.items()), origin, args, typ)  #376 (line in Coconut source)
                            continue  #376 (line in Coconut source)
                        else:  #376 (line in Coconut source)
                            return _coconut_tail_call_of(_convert_to)(set(x.items()), origin, args, typ)  #376 (line in Coconut source)

                    else:  #375 (line in Coconut source)
                        _coconut_match_check_13 = False  #375 (line in Coconut source)

            if not _coconut_match_check_13:  #377 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #377 (line in Coconut source)
                if TYPE_CHECKING:  #377 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #377 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #377 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_sentinel  #377 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_sentinel  #377 (line in Coconut source)
                    x = _coconut_sentinel  #377 (line in Coconut source)
                    origin = _coconut_sentinel  #377 (line in Coconut source)
                    args = _coconut_sentinel  #377 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #377 (line in Coconut source)
                    if (isinstance)(_coconut_match_args[0], set):  #377 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[0]  #377 (line in Coconut source)
                        _coconut_match_set_name_origin = _coconut_match_args[1]  #377 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_args[2]  #377 (line in Coconut source)
                        if not _coconut_match_kwargs:  #377 (line in Coconut source)
                            _coconut_match_check_13 = True  #377 (line in Coconut source)
                if _coconut_match_check_13:  #377 (line in Coconut source)
                    x = _coconut_match_set_name_x  #377 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #377 (line in Coconut source)
                    args = _coconut_match_set_name_args  #377 (line in Coconut source)
                    if _is_kind(origin, _Set):  #377 (line in Coconut source)

                        return _coconut_tail_call_of(((frozenset if origin is frozenset else ident)))({_convert(y, elem) for y in x for elem in args or (None,)})  #378 (line in Coconut source)
                    else:  #377 (line in Coconut source)
                        _coconut_match_check_13 = False  #377 (line in Coconut source)

            if not _coconut_match_check_13:  #379 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #379 (line in Coconut source)
                if TYPE_CHECKING:  #379 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #379 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #379 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_sentinel  #379 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_sentinel  #379 (line in Coconut source)
                    x = _coconut_sentinel  #379 (line in Coconut source)
                    origin = _coconut_sentinel  #379 (line in Coconut source)
                    args = _coconut_sentinel  #379 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #379 (line in Coconut source)
                    if (isinstance)(_coconut_match_args[0], dict):  #379 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[0]  #379 (line in Coconut source)
                        _coconut_match_set_name_origin = _coconut_match_args[1]  #379 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_args[2]  #379 (line in Coconut source)
                        if not _coconut_match_kwargs:  #379 (line in Coconut source)
                            _coconut_match_check_13 = True  #379 (line in Coconut source)
                if _coconut_match_check_13:  #379 (line in Coconut source)
                    x = _coconut_match_set_name_x  #379 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #379 (line in Coconut source)
                    args = _coconut_match_set_name_args  #379 (line in Coconut source)
                    if _is_kind(origin, _Mapping):  #379 (line in Coconut source)

                        _coconut_where_key_0, _coconut_where_value_0 = args or (None, None)  #381 (line in Coconut source)
                        return _coconut_tail_call_of(((frozendict if origin is frozendict else ident)))({_convert(k, _coconut_where_key_0): _convert(v, _coconut_where_value_0) for k, v in x.items()})  #380 (line in Coconut source)

                    else:  #379 (line in Coconut source)
                        _coconut_match_check_13 = False  #379 (line in Coconut source)

            if not _coconut_match_check_13:  #382 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #382 (line in Coconut source)
                if TYPE_CHECKING:  #382 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #382 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #382 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_sentinel  #382 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_sentinel  #382 (line in Coconut source)
                    x = _coconut_sentinel  #382 (line in Coconut source)
                    origin = _coconut_sentinel  #382 (line in Coconut source)
                    args = _coconut_sentinel  #382 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #382 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #382 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #382 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[2]  #382 (line in Coconut source)
                    if not _coconut_match_kwargs:  #382 (line in Coconut source)
                        _coconut_match_check_13 = True  #382 (line in Coconut source)
                if _coconut_match_check_13:  #382 (line in Coconut source)
                    x = _coconut_match_set_name_x  #382 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #382 (line in Coconut source)
                    args = _coconut_match_set_name_args  #382 (line in Coconut source)
                    if (hasattr)(x, "_fields") and _is_kind(type(x), origin):  #382 (line in Coconut source)

                        return _coconut_tail_call_of(type(x))(*map(_convert, tuple.__iter__(x), _types_of_fields(type(x), args, origin)))  #383 (line in Coconut source)
                    else:  #382 (line in Coconut source)
                        _coconut_match_check_13 = False  #382 (line in Coconut source)

            if not _coconut_match_check_13:  #384 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #384 (line in Coconut source)
                if TYPE_CHECKING:  #384 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #384 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #384 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_sentinel  #384 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_sentinel  #384 (line in Coconut source)
                    x = _coconut_sentinel  #384 (line in Coconut source)
                    origin = _coconut_sentinel  #384 (line in Coconut source)
                    typ = _coconut_sentinel  #384 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("typ" in _coconut_match_kwargs)):  #384 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #384 (line in Coconut source)
                    _coconut_match_temp_90 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("typ")  #384 (line in Coconut source)
                    if (isinstance)(_coconut_match_args[1], type):  #384 (line in Coconut source)
                        _coconut_match_set_name_origin = _coconut_match_args[1]  #384 (line in Coconut source)
                        _coconut_match_set_name_typ = _coconut_match_temp_90  #384 (line in Coconut source)
                        if not _coconut_match_kwargs:  #384 (line in Coconut source)
                            _coconut_match_check_13 = True  #384 (line in Coconut source)
                if _coconut_match_check_13:  #384 (line in Coconut source)
                    x = _coconut_match_set_name_x  #384 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #384 (line in Coconut source)
                    typ = _coconut_match_set_name_typ  #384 (line in Coconut source)
                    if not getattr(origin, "_is_protocol", False):  #384 (line in Coconut source)

                        if (isinstance)(x, origin):  #385 (line in Coconut source)
                            return x  #385 (line in Coconut source)
                        return _coconut_tail_call_of(_mismatch)(x, typ)  #385 (line in Coconut source)
# a type variable, or something else that a value can't be checked against
                    else:  #384 (line in Coconut source)
                        _coconut_match_check_13 = False  #384 (line in Coconut source)

            if not _coconut_match_check_13:  #387 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #387 (line in Coconut source)
                if TYPE_CHECKING:  #387 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #387 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #387 (line in Coconut source)
                    x = _coconut_sentinel  #387 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs):  #387 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #387 (line in Coconut source)
                    if not _coconut_match_kwargs:  #387 (line in Coconut source)
                        _coconut_match_check_13 = True  #387 (line in Coconut source)
                if _coconut_match_check_13:  #387 (line in Coconut source)
                    x = _coconut_match_set_name_x  #387 (line in Coconut source)

                    return x  #387 (line in Coconut source)



            if _coconut_match_check_13 is False:  #358 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _convert_to:', _coconut_match_args, _coconut_match_kwargs)  #358 (line in Coconut source)
            return None  #358 (line in Coconut source)

    _coconut_recursive_func_3 = _convert_to  #358 (line in Coconut source)



def _convert_to_any(x: T.Any, types: T.Tuple[T.Any, ...], typ: T.Any) -> T.Any:  #390 (line in Coconut source)
    """What was read as x, as the type of a union that needs no conversion, or else as the first that fits."""  #391 (line in Coconut source)
    converted = [r.result for r in (safe_call(_convert, x, tp) for tp in types) if r]  #392 (line in Coconut source)
    if not converted:  #393 (line in Coconut source)
        _mismatch(x, typ)  #394 (line in Coconut source)
    return next((y for y in converted if type(y) is type(x) and y == x), converted[0])  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_convert_to_any)  #390 (line in Coconut source)


def _types_of_fields(cls: T.Any, args: T.Tuple[T.Any, ...], owner: T.Any) -> T.Tuple[T.Any, ...]:  #398 (line in Coconut source)
    """The types of cls's fields, or None for each if its annotations can't be resolved (as for a local type)."""  #399 (line in Coconut source)
    types = safe_call(field_types, cls, args, owner).result_or(None)  #400 (line in Coconut source)
    return (None,) * len(cls._fields) if types is None else tuple(types.values())  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_types_of_fields)  #398 (line in Coconut source)


if TYPE_CHECKING:  #404 (line in Coconut source)
    @_coconut_tco  #404 (line in Coconut source)
    def _reads_as(typ: T.Any, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #404 (line in Coconut source)
        """reads, for a type that might have a Read instance: its own __readsPrec__(d, s)."""  #404 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #404 (line in Coconut source)
else:  #404 (line in Coconut source)
    @_coconut_tco  #404 (line in Coconut source)
    @_coconut_match_params('0 typ, s', {"typ": 'T.Any', "s": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #405 (line in Coconut source)
    def _reads_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #404 (line in Coconut source)
        """reads, for a type that might have a Read instance: its own __readsPrec__(d, s)."""  #404 (line in Coconut source)

        _coconut_match_check_14 = False  # type: _coconut.bool  #404 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #404 (line in Coconut source)

        if TYPE_CHECKING:  #404 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #404 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #404 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #404 (line in Coconut source)
        if not _coconut_match_check_14:  #407 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #407 (line in Coconut source)
            if TYPE_CHECKING:  #407 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #407 (line in Coconut source)
                s = _coconut_sentinel  #407 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #407 (line in Coconut source)
                if _coconut_match_args[0] is None:  #407 (line in Coconut source)
                    _coconut_match_temp_91 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #407 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_91  #407 (line in Coconut source)
                    if not _coconut_match_kwargs:  #407 (line in Coconut source)
                        _coconut_match_check_14 = True  #407 (line in Coconut source)
            if _coconut_match_check_14:  #407 (line in Coconut source)
                s = _coconut_match_set_name_s  #407 (line in Coconut source)

                return _coconut_tail_call_of(reads)(s)  #407 (line in Coconut source)

        if not _coconut_match_check_14:  #408 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #408 (line in Coconut source)
            if TYPE_CHECKING:  #408 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #408 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_sentinel  #408 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #408 (line in Coconut source)
                typ = _coconut_sentinel  #408 (line in Coconut source)
                s = _coconut_sentinel  #408 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("typ" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #408 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("typ")  #408 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #408 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_match_temp_92  #408 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_93  #408 (line in Coconut source)
                if not _coconut_match_kwargs:  #408 (line in Coconut source)
                    _coconut_match_check_14 = True  #408 (line in Coconut source)
            if _coconut_match_check_14:  #408 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #408 (line in Coconut source)
                s = _coconut_match_set_name_s  #408 (line in Coconut source)
                if (defines)(unalias(typ), "__readsPrec__"):  #408 (line in Coconut source)

                    return _coconut_tail_call_of(method(unalias(typ), "__readsPrec__"))(0, s)  #408 (line in Coconut source)
                else:  #408 (line in Coconut source)
                    _coconut_match_check_14 = False  #408 (line in Coconut source)

        if not _coconut_match_check_14:  #409 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #409 (line in Coconut source)
            if TYPE_CHECKING:  #409 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #409 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #409 (line in Coconut source)
                s = _coconut_sentinel  #409 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #409 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #409 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_94  #409 (line in Coconut source)
                if not _coconut_match_kwargs:  #409 (line in Coconut source)
                    _coconut_match_check_14 = True  #409 (line in Coconut source)
            if _coconut_match_check_14:  #409 (line in Coconut source)
                s = _coconut_match_set_name_s  #409 (line in Coconut source)

                return _coconut_tail_call_of(reads)(s)  #409 (line in Coconut source)



        if _coconut_match_check_14 is False:  #404 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _reads_as:', _coconut_match_args, _coconut_match_kwargs)  #404 (line in Coconut source)




if TYPE_CHECKING:  #412 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #412 (line in Coconut source)
    @_coconut.typing.overload  #412 (line in Coconut source)
    @_coconut_tco  #412 (line in Coconut source)
    def read(s: str) -> T.Any:  #412 (line in Coconut source)
        """
    read :: Read a => String -> a
    -- read(s) parses s as Haskell syntax (see Read); read(s, T) also
    --  checks that the result is a T, converting the numbers and containers
    --  in it if necessary (e.g. read("1", float) == 1.0, and read("Just [1]",
    --  Maybe[T.List[float]]) == Just([1.0])). A type can read itself, with a static
    --  method __readsPrec__(d, s) that's a ReadS.
    """  #412 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #412 (line in Coconut source)
    @_coconut.typing.overload  #412 (line in Coconut source)
    @_coconut_tco  #412 (line in Coconut source)
    def read(s: str, typ: TypeForm[_coconut_typevar_A_2]) -> _coconut_typevar_A_2:  #412 (line in Coconut source)
        """
    read :: Read a => String -> a
    -- read(s) parses s as Haskell syntax (see Read); read(s, T) also
    --  checks that the result is a T, converting the numbers and containers
    --  in it if necessary (e.g. read("1", float) == 1.0, and read("Just [1]",
    --  Maybe[T.List[float]]) == Just([1.0])). A type can read itself, with a static
    --  method __readsPrec__(d, s) that's a ReadS.
    """  #412 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #412 (line in Coconut source)
    @_coconut_tco  #412 (line in Coconut source)
    def read(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #412 (line in Coconut source)
        """
    read :: Read a => String -> a
    -- read(s) parses s as Haskell syntax (see Read); read(s, T) also
    --  checks that the result is a T, converting the numbers and containers
    --  in it if necessary (e.g. read("1", float) == 1.0, and read("Just [1]",
    --  Maybe[T.List[float]]) == Just([1.0])). A type can read itself, with a static
    --  method __readsPrec__(d, s) that's a ReadS.
    """  #412 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #412 (line in Coconut source)
else:  #412 (line in Coconut source)
    @_coconut_tco  #412 (line in Coconut source)
    @_coconut_match_params('0 s, typ=None')  #420 (line in Coconut source)
    def read(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #412 (line in Coconut source)
        """
    read :: Read a => String -> a
    -- read(s) parses s as Haskell syntax (see Read); read(s, T) also
    --  checks that the result is a T, converting the numbers and containers
    --  in it if necessary (e.g. read("1", float) == 1.0, and read("Just [1]",
    --  Maybe[T.List[float]]) == Just([1.0])). A type can read itself, with a static
    --  method __readsPrec__(d, s) that's a ReadS.
    """  #412 (line in Coconut source)

        _coconut_match_check_15 = False  # type: _coconut.bool  #412 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #412 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #412 (line in Coconut source)
        if not _coconut_match_check_15:  #423 (line in Coconut source)
            if TYPE_CHECKING:  #423 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #423 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_sentinel  #423 (line in Coconut source)
                s = _coconut_sentinel  #423 (line in Coconut source)
                typ = _coconut_sentinel  #423 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "typ" in _coconut_match_kwargs)):  #423 (line in Coconut source)
                _coconut_match_temp_95 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #423 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ") if "typ" in _coconut_match_kwargs else _coconut_sentinel  #423 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_95  #423 (line in Coconut source)
                if _coconut_match_temp_96 is _coconut_sentinel:  #423 (line in Coconut source)
                    _coconut_match_temp_96 = None  #423 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_match_temp_96  #423 (line in Coconut source)
                if not _coconut_match_kwargs:  #423 (line in Coconut source)
                    _coconut_match_check_15 = True  #423 (line in Coconut source)
            if _coconut_match_check_15:  #423 (line in Coconut source)
                s = _coconut_match_set_name_s  #423 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #423 (line in Coconut source)

                _coconut_case_match_to_0 = [x for x, t in _reads_as(typ, s) if lex(t) == [("", ""),]]  #424 (line in Coconut source)
                _coconut_case_match_check_0 = False  # type: _coconut.bool  #425 (line in Coconut source)
                if TYPE_CHECKING:  #425 (line in Coconut source)
                    _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #425 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #425 (line in Coconut source)
                    x = _coconut_sentinel  #425 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #425 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_case_match_to_0[0]  #425 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #425 (line in Coconut source)
                if _coconut_case_match_check_0:  #425 (line in Coconut source)
                    x = _coconut_match_set_name_x  #425 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #425 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [x]:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #425 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #425 (line in Coconut source)
                    return _coconut_tail_call_of(_convert)(x, typ)  #426 (line in Coconut source)
                if _coconut_case_match_check_0 is False:  #427 (line in Coconut source)
                    if TYPE_CHECKING:  #427 (line in Coconut source)
                        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #427 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #427 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #427 (line in Coconut source)
                    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #427 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case []:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #427 (line in Coconut source)
                    if _coconut_case_match_check_0 is True:  #427 (line in Coconut source)
                        raise ValueError("Prelude.read: no parse")  #428 (line in Coconut source)
                if _coconut_case_match_check_0 is False:  #429 (line in Coconut source)
                    if TYPE_CHECKING:  #429 (line in Coconut source)
                        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #429 (line in Coconut source)
                    several = _coconut_case_match_to_0  #429 (line in Coconut source)
                    return _coconut_tail_call_of(_only)([r.result for r in (safe_call(_convert, x, typ) for x in several) if r])  #430 (line in Coconut source)



        if _coconut_match_check_15 is False:  #412 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def read[A]:', _coconut_match_args, _coconut_match_kwargs)  #412 (line in Coconut source)




def _only(xs: T.List[T.Any]) -> T.Any:  #433 (line in Coconut source)
    """The one of several parses that's of the type that was asked for."""  #434 (line in Coconut source)
    if len(xs) != 1:  #435 (line in Coconut source)
        raise ValueError("Prelude.read: ambiguous parse")  #436 (line in Coconut source)
    return xs[0]  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_only)  #433 (line in Coconut source)


__all__ = [  #440 (line in Coconut source)
    "Read",  #441 (line in Coconut source)
    "ReadS",  #442 (line in Coconut source)
    "lexDigits",  #443 (line in Coconut source)
    "readLitChar",  #444 (line in Coconut source)
    "lexLitChar",  #445 (line in Coconut source)
    "lex",  #446 (line in Coconut source)
    "readsPrec",  #447 (line in Coconut source)
    "reads",  #448 (line in Coconut source)
    "readParen",  #449 (line in Coconut source)
    "readList",  #450 (line in Coconut source)
    "read"]  #451 (line in Coconut source)
