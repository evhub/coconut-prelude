#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1d23e3c3

# Compiled with Coconut version 3.4.0-post_dev31
# This file was compiled from ../../prelude-source/base/read.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
The Read type class: parsing values from Haskell syntax.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev31', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
from prelude.util import _constructors_named  #10 (line in Coconut source)
from prelude.util import field_types  #10 (line in Coconut source)
from prelude.util import readable_infix_constructors  #10 (line in Coconut source)
from prelude.util import type_parts  #10 (line in Coconut source)
from prelude.util import unalias  #10 (line in Coconut source)


class Read(T.Protocol):  #13 (line in Coconut source)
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
    """  #25 (line in Coconut source)


#: type ReadS a = String -> [(a, String)]
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #29 (line in Coconut source)
if TYPE_CHECKING:  #29 (line in Coconut source)
    ReadS = _coconut.TypeAliasType("ReadS", '_coconut.typing.Callable[[str], _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_0, str])]]', type_params=(_coconut_typevar_A_0,))  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    ReadS = _coconut_type_alias('ReadS', '_coconut.typing.Callable[[str], _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_0, str])]]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #29 (line in Coconut source)



# Lexing:

_single_chars = ",;()[]{}_`"  #34 (line in Coconut source)
_symbol_chars = "!@#$%&*+./<=>?\\^|:-~"  #35 (line in Coconut source)


def _is_id_char(c: str) -> bool:  #38 (line in Coconut source)
    return c.isalnum() or c in "_'"  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_id_char)  #38 (line in Coconut source)


def _span(pred: _coconut.typing.Callable[[str], bool], s: str) -> (_coconut.typing.Tuple[str, str]):  #42 (line in Coconut source)
    _coconut_where_n_0 = (  #44 (line in Coconut source)
        (len)(  #48 (line in Coconut source)
        (tuple)(  #47 (line in Coconut source)
        (takewhile)(pred, s))))  #46 (line in Coconut source)


    return (s[:_coconut_where_n_0], s[_coconut_where_n_0:])  #43 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_span)  #42 (line in Coconut source)


def lexDigits(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #52 (line in Coconut source)
    """
    import Numeric
    lexDigits :: ReadS String
    """  #56 (line in Coconut source)
    _coconut_where_ds_0, _coconut_where_rest_0 = _span(((lambda _coconut_obj: _coconut_obj.isdigit()) if TYPE_CHECKING else _coconut.operator.methodcaller("isdigit")), s)  #58 (line in Coconut source)


    return [(_coconut_where_ds_0, _coconut_where_rest_0),] if _coconut_where_ds_0 else []  #57 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lexDigits)  #52 (line in Coconut source)


if TYPE_CHECKING:  #61 (line in Coconut source)
    def _lex_exp(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #61 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #61 (line in Coconut source)
else:  #61 (line in Coconut source)
    @_coconut_match_params('0 s', {"s": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'})  #61 (line in Coconut source)
    def _lex_exp(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #61 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #61 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #61 (line in Coconut source)

        if TYPE_CHECKING:  #61 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #61 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #61 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #61 (line in Coconut source)
        if not _coconut_match_check_0:  #63 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #63 (line in Coconut source)
            if TYPE_CHECKING:  #63 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #63 (line in Coconut source)
                s = _coconut_sentinel  #63 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #63 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #63 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_0  #63 (line in Coconut source)
                if not _coconut_match_kwargs:  #63 (line in Coconut source)
                    _coconut_match_check_0 = True  #63 (line in Coconut source)
            if _coconut_match_check_0:  #63 (line in Coconut source)
                s = _coconut_match_set_name_s  #63 (line in Coconut source)
                if s[:1] in ("e", "E"):  #63 (line in Coconut source)

                    signed = [(s[:2] + ds, u) for ds, u in lexDigits(s[2:])] if s[1:2] in ("+", "-") else []  #64 (line in Coconut source)
                    unsigned = [(s[0] + ds, u) for ds, u in lexDigits(s[1:])]  #65 (line in Coconut source)
                    return (signed + unsigned) or [("", s),]  #66 (line in Coconut source)
                else:  #63 (line in Coconut source)
                    _coconut_match_check_0 = False  #63 (line in Coconut source)

        if not _coconut_match_check_0:  #67 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #67 (line in Coconut source)
            if TYPE_CHECKING:  #67 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #67 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #67 (line in Coconut source)
                s = _coconut_sentinel  #67 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #67 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #67 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_1  #67 (line in Coconut source)
                if not _coconut_match_kwargs:  #67 (line in Coconut source)
                    _coconut_match_check_0 = True  #67 (line in Coconut source)
            if _coconut_match_check_0:  #67 (line in Coconut source)
                s = _coconut_match_set_name_s  #67 (line in Coconut source)

                return [("", s),]  #67 (line in Coconut source)



        if _coconut_match_check_0 is False:  #61 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _lex_exp:', _coconut_match_args)  #61 (line in Coconut source)




if TYPE_CHECKING:  #70 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    def _lex_frac_exp(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #70 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    @_coconut_match_params('0 s', {"s": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'})  #71 (line in Coconut source)
    def _lex_frac_exp(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #70 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #70 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #70 (line in Coconut source)

        if TYPE_CHECKING:  #70 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #70 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #70 (line in Coconut source)
        if not _coconut_match_check_1:  #72 (line in Coconut source)
            if TYPE_CHECKING:  #72 (line in Coconut source)
                _coconut_match_set_name_frac = _coconut_sentinel  #72 (line in Coconut source)
                frac = _coconut_sentinel  #72 (line in Coconut source)
            if _coconut_match_args_len == 1:  #72 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith(".")):  #72 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0][1:]  #72 (line in Coconut source)
                    _coconut_match_set_name_frac = _coconut_match_temp_2  #72 (line in Coconut source)
                    if not _coconut_match_kwargs:  #72 (line in Coconut source)
                        _coconut_match_check_1 = True  #72 (line in Coconut source)
            if _coconut_match_check_1:  #72 (line in Coconut source)
                frac = _coconut_match_set_name_frac  #72 (line in Coconut source)
                if frac[:1].isdigit():  #72 (line in Coconut source)

                    return [("." + ds + e, u) for ds, t in lexDigits(frac) for e, u in _lex_exp(t)]  #72 (line in Coconut source)
                else:  #72 (line in Coconut source)
                    _coconut_match_check_1 = False  #72 (line in Coconut source)

        if not _coconut_match_check_1:  #73 (line in Coconut source)
            if TYPE_CHECKING:  #73 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #73 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #73 (line in Coconut source)
                s = _coconut_sentinel  #73 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #73 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #73 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_3  #73 (line in Coconut source)
                if not _coconut_match_kwargs:  #73 (line in Coconut source)
                    _coconut_match_check_1 = True  #73 (line in Coconut source)
            if _coconut_match_check_1:  #73 (line in Coconut source)
                s = _coconut_match_set_name_s  #73 (line in Coconut source)

                return _coconut_tail_call_of(_lex_exp)(s)  #73 (line in Coconut source)



        if _coconut_match_check_1 is False:  #70 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _lex_frac_exp:', _coconut_match_args)  #70 (line in Coconut source)




_ascii_names: T.Tuple[str, ...] = (  #76 (line in Coconut source)
    "NUL", "SOH", "STX", "ETX", "EOT", "ENQ", "ACK", "BEL", "BS", "HT", "LF", "VT",  #77 (line in Coconut source)
    "FF", "CR", "SO", "SI", "DLE", "DC1", "DC2", "DC3", "DC4", "NAK", "SYN", "ETB",  #78 (line in Coconut source)
    "CAN", "EM", "SUB", "ESC", "FS", "GS", "RS", "US", "SP")  #79 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #76 (line in Coconut source)

#: the characters with ASCII control names (and SP and DEL)
_ascii_codes: T.Dict[str, str] = {**{name: chr(i) for i, name in enumerate(_ascii_names)}, "DEL": "\x7f"}  #83 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #83 (line in Coconut source)

#: longest first, so that SOH isn't read as SO followed by H
_ascii_by_length: T.List[str] = sorted(_ascii_codes, key=len, reverse=True)  #86 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #86 (line in Coconut source)

_simple_escapes: T.Dict[str, str] = {  #88 (line in Coconut source)
    "a": "\a",  #89 (line in Coconut source)
    "b": "\b",  #90 (line in Coconut source)
    "f": "\f",  #91 (line in Coconut source)
    "n": "\n",  #92 (line in Coconut source)
    "r": "\r",  #93 (line in Coconut source)
    "t": "\t",  #94 (line in Coconut source)
    "v": "\v",  #95 (line in Coconut source)
    "\\": "\\",  #96 (line in Coconut source)
    '"': '"',  #97 (line in Coconut source)
    "'": "'"}  #98 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #88 (line in Coconut source)


def _char_in_base(base: int, digits: str, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #102 (line in Coconut source)
    _coconut_where_ds_1, _coconut_where_rest_1 = _span(lambda c: c in digits, s)  #104 (line in Coconut source)


    return [(chr(int(_coconut_where_ds_1, base)), _coconut_where_rest_1),] if _coconut_where_ds_1 else []  #103 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_char_in_base)  #102 (line in Coconut source)


if TYPE_CHECKING:  #107 (line in Coconut source)
    @_coconut_tco  #107 (line in Coconut source)
    def readLitChar(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #107 (line in Coconut source)
        """
    import Data.Char
    readLitChar :: ReadS Char
    -- reads one (possibly escaped) character, as it would appear in a
    --  Haskell character or string literal
    """  #107 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #107 (line in Coconut source)
else:  #107 (line in Coconut source)
    @_coconut_tco  #107 (line in Coconut source)
    @_coconut_match_params('0 s', {"s": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'})  #113 (line in Coconut source)
    def readLitChar(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #107 (line in Coconut source)
        """
    import Data.Char
    readLitChar :: ReadS Char
    -- reads one (possibly escaped) character, as it would appear in a
    --  Haskell character or string literal
    """  #107 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #107 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #107 (line in Coconut source)

        if TYPE_CHECKING:  #107 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #107 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #107 (line in Coconut source)
        if not _coconut_match_check_2:  #115 (line in Coconut source)
            if _coconut_match_args_len == 1:  #115 (line in Coconut source)
                if _coconut_match_args[0] == "":  #115 (line in Coconut source)
                    if not _coconut_match_kwargs:  #115 (line in Coconut source)
                        _coconut_match_check_2 = True  #115 (line in Coconut source)
            if _coconut_match_check_2:  #115 (line in Coconut source)

                return []  #115 (line in Coconut source)

        if not _coconut_match_check_2:  #116 (line in Coconut source)
            if TYPE_CHECKING:  #116 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #116 (line in Coconut source)
                _coconut_match_set_name_esc = _coconut_sentinel  #116 (line in Coconut source)
                esc = _coconut_sentinel  #116 (line in Coconut source)
            if _coconut_match_args_len == 1:  #116 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("\\")):  #116 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0][1:]  #116 (line in Coconut source)
                    _coconut_match_set_name_esc = _coconut_match_temp_4  #116 (line in Coconut source)
                    if not _coconut_match_kwargs:  #116 (line in Coconut source)
                        _coconut_match_check_2 = True  #116 (line in Coconut source)
            if _coconut_match_check_2:  #116 (line in Coconut source)
                esc = _coconut_match_set_name_esc  #116 (line in Coconut source)
                if esc[:1] in _simple_escapes and esc[:1]:  #116 (line in Coconut source)

                    return [(_simple_escapes[esc[0]], esc[1:]),]  #116 (line in Coconut source)
                else:  #116 (line in Coconut source)
                    _coconut_match_check_2 = False  #116 (line in Coconut source)

        if not _coconut_match_check_2:  #117 (line in Coconut source)
            if TYPE_CHECKING:  #117 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #117 (line in Coconut source)
                _coconut_match_set_name_esc = _coconut_sentinel  #117 (line in Coconut source)
                esc = _coconut_sentinel  #117 (line in Coconut source)
            if _coconut_match_args_len == 1:  #117 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 2) and (_coconut_match_args[0].startswith("\\^")):  #117 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0][2:]  #117 (line in Coconut source)
                    _coconut_match_set_name_esc = _coconut_match_temp_5  #117 (line in Coconut source)
                    if not _coconut_match_kwargs:  #117 (line in Coconut source)
                        _coconut_match_check_2 = True  #117 (line in Coconut source)
            if _coconut_match_check_2:  #117 (line in Coconut source)
                esc = _coconut_match_set_name_esc  #117 (line in Coconut source)
                if esc[:1] and "@" <= esc[0] <= "_":  #117 (line in Coconut source)

                    return [(chr(ord(esc[0]) - 64), esc[1:]),]  #117 (line in Coconut source)
                else:  #117 (line in Coconut source)
                    _coconut_match_check_2 = False  #117 (line in Coconut source)

        if not _coconut_match_check_2:  #118 (line in Coconut source)
            if TYPE_CHECKING:  #118 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #118 (line in Coconut source)
                _coconut_match_set_name_esc = _coconut_sentinel  #118 (line in Coconut source)
                esc = _coconut_sentinel  #118 (line in Coconut source)
            if _coconut_match_args_len == 1:  #118 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("\\")):  #118 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0][1:]  #118 (line in Coconut source)
                    _coconut_match_set_name_esc = _coconut_match_temp_6  #118 (line in Coconut source)
                    if not _coconut_match_kwargs:  #118 (line in Coconut source)
                        _coconut_match_check_2 = True  #118 (line in Coconut source)
            if _coconut_match_check_2:  #118 (line in Coconut source)
                esc = _coconut_match_set_name_esc  #118 (line in Coconut source)
                if esc[:1].isdigit():  #118 (line in Coconut source)

                    return _coconut_tail_call_of(_char_in_base)(10, "0123456789", esc)  #118 (line in Coconut source)
                else:  #118 (line in Coconut source)
                    _coconut_match_check_2 = False  #118 (line in Coconut source)

        if not _coconut_match_check_2:  #119 (line in Coconut source)
            if TYPE_CHECKING:  #119 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #119 (line in Coconut source)
                _coconut_match_set_name_esc = _coconut_sentinel  #119 (line in Coconut source)
                esc = _coconut_sentinel  #119 (line in Coconut source)
            if _coconut_match_args_len == 1:  #119 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 2) and (_coconut_match_args[0].startswith("\\x")):  #119 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0][2:]  #119 (line in Coconut source)
                    _coconut_match_set_name_esc = _coconut_match_temp_7  #119 (line in Coconut source)
                    if not _coconut_match_kwargs:  #119 (line in Coconut source)
                        _coconut_match_check_2 = True  #119 (line in Coconut source)
            if _coconut_match_check_2:  #119 (line in Coconut source)
                esc = _coconut_match_set_name_esc  #119 (line in Coconut source)

                return _coconut_tail_call_of(_char_in_base)(16, "0123456789abcdefABCDEF", esc)  #119 (line in Coconut source)

        if not _coconut_match_check_2:  #120 (line in Coconut source)
            if TYPE_CHECKING:  #120 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #120 (line in Coconut source)
                _coconut_match_set_name_esc = _coconut_sentinel  #120 (line in Coconut source)
                esc = _coconut_sentinel  #120 (line in Coconut source)
            if _coconut_match_args_len == 1:  #120 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 2) and (_coconut_match_args[0].startswith("\\o")):  #120 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0][2:]  #120 (line in Coconut source)
                    _coconut_match_set_name_esc = _coconut_match_temp_8  #120 (line in Coconut source)
                    if not _coconut_match_kwargs:  #120 (line in Coconut source)
                        _coconut_match_check_2 = True  #120 (line in Coconut source)
            if _coconut_match_check_2:  #120 (line in Coconut source)
                esc = _coconut_match_set_name_esc  #120 (line in Coconut source)

                return _coconut_tail_call_of(_char_in_base)(8, "01234567", esc)  #120 (line in Coconut source)

        if not _coconut_match_check_2:  #121 (line in Coconut source)
            if TYPE_CHECKING:  #121 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #121 (line in Coconut source)
                _coconut_match_set_name_esc = _coconut_sentinel  #121 (line in Coconut source)
                esc = _coconut_sentinel  #121 (line in Coconut source)
            if _coconut_match_args_len == 1:  #121 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("\\")):  #121 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0][1:]  #121 (line in Coconut source)
                    _coconut_match_set_name_esc = _coconut_match_temp_9  #121 (line in Coconut source)
                    if not _coconut_match_kwargs:  #121 (line in Coconut source)
                        _coconut_match_check_2 = True  #121 (line in Coconut source)
            if _coconut_match_check_2:  #121 (line in Coconut source)
                esc = _coconut_match_set_name_esc  #121 (line in Coconut source)

                return [(_ascii_codes[name], esc[len(name):]) for name in _ascii_by_length if esc.startswith(name)][  #121 (line in Coconut source)
                    :1]  #122 (line in Coconut source)

        if not _coconut_match_check_2:  #124 (line in Coconut source)
            if TYPE_CHECKING:  #124 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #124 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #124 (line in Coconut source)
                s = _coconut_sentinel  #124 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #124 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #124 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_10  #124 (line in Coconut source)
                if not _coconut_match_kwargs:  #124 (line in Coconut source)
                    _coconut_match_check_2 = True  #124 (line in Coconut source)
            if _coconut_match_check_2:  #124 (line in Coconut source)
                s = _coconut_match_set_name_s  #124 (line in Coconut source)

                return [(s[0], s[1:]),]  #124 (line in Coconut source)



        if _coconut_match_check_2 is False:  #107 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def readLitChar:', _coconut_match_args)  #107 (line in Coconut source)




def lexLitChar(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #127 (line in Coconut source)
    """
    import Data.Char
    lexLitChar :: ReadS String
    -- like readLitChar, but returns the unprocessed text of the character
    """  #132 (line in Coconut source)
    return [(s[:len(s) - len(rest)], rest) for _, rest in readLitChar(s)]  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lexLitChar)  #127 (line in Coconut source)


if TYPE_CHECKING:  #136 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    def _read_string_body(acc: T.Tuple[str, ...], rest: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #136 (line in Coconut source)
        """Read the rest of a string literal after its opening quote, after the characters in acc."""  #136 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #136 (line in Coconut source)
else:  #136 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    @_coconut_match_params('0 acc, rest', {"acc": 'T.Tuple[str, ...]', "rest": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'})  #137 (line in Coconut source)
    def _read_string_body(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #136 (line in Coconut source)
        """Read the rest of a string literal after its opening quote, after the characters in acc."""  #136 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #136 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #136 (line in Coconut source)
        while True:  #136 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #136 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #136 (line in Coconut source)

            if TYPE_CHECKING:  #136 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #136 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #136 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #136 (line in Coconut source)
            if not _coconut_match_check_3:  #139 (line in Coconut source)
                if _coconut_match_args_len == 2:  #139 (line in Coconut source)
                    if _coconut_match_args[1] == "":  #139 (line in Coconut source)
                        if not _coconut_match_kwargs:  #139 (line in Coconut source)
                            _coconut_match_check_3 = True  #139 (line in Coconut source)
                if _coconut_match_check_3:  #139 (line in Coconut source)

                    return []  #139 (line in Coconut source)

            if not _coconut_match_check_3:  #140 (line in Coconut source)
                if TYPE_CHECKING:  #140 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #140 (line in Coconut source)
                    _coconut_match_set_name_acc = _coconut_sentinel  #140 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #140 (line in Coconut source)
                    acc = _coconut_sentinel  #140 (line in Coconut source)
                    rest = _coconut_sentinel  #140 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs):  #140 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith('"')):  #140 (line in Coconut source)
                        _coconut_match_set_name_acc = _coconut_match_args[0]  #140 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_args[1][1:]  #140 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_11  #140 (line in Coconut source)
                        if not _coconut_match_kwargs:  #140 (line in Coconut source)
                            _coconut_match_check_3 = True  #140 (line in Coconut source)
                if _coconut_match_check_3:  #140 (line in Coconut source)
                    acc = _coconut_match_set_name_acc  #140 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #140 (line in Coconut source)

                    return [("".join(acc), rest),]  #140 (line in Coconut source)

            if not _coconut_match_check_3:  #141 (line in Coconut source)
                if TYPE_CHECKING:  #141 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #141 (line in Coconut source)
                    _coconut_match_set_name_acc = _coconut_sentinel  #141 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #141 (line in Coconut source)
                    acc = _coconut_sentinel  #141 (line in Coconut source)
                    rest = _coconut_sentinel  #141 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs):  #141 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 2) and (_coconut_match_args[1].startswith("\\&")):  #141 (line in Coconut source)
                        _coconut_match_set_name_acc = _coconut_match_args[0]  #141 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_args[1][2:]  #141 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_12  #141 (line in Coconut source)
                        if not _coconut_match_kwargs:  #141 (line in Coconut source)
                            _coconut_match_check_3 = True  #141 (line in Coconut source)
                if _coconut_match_check_3:  #141 (line in Coconut source)
                    acc = _coconut_match_set_name_acc  #141 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #141 (line in Coconut source)
# a string gap: backslash, whitespace, backslash
                    try:  #141 (line in Coconut source)
                        _coconut_tre_check_0 = _read_string_body is _coconut_recursive_func_0  #141 (line in Coconut source)
                    except _coconut.NameError:  #141 (line in Coconut source)
                        _coconut_tre_check_0 = False  #141 (line in Coconut source)
                    if _coconut_tre_check_0:  #141 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(acc, rest)  #141 (line in Coconut source)
                        continue  #141 (line in Coconut source)
                    else:  #141 (line in Coconut source)
                        return _coconut_tail_call_of(_read_string_body)(acc, rest)  #141 (line in Coconut source)



            if not _coconut_match_check_3:  #143 (line in Coconut source)
                if TYPE_CHECKING:  #143 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #143 (line in Coconut source)
                    _coconut_match_set_name_acc = _coconut_sentinel  #143 (line in Coconut source)
                    _coconut_match_set_name_gap = _coconut_sentinel  #143 (line in Coconut source)
                    acc = _coconut_sentinel  #143 (line in Coconut source)
                    gap = _coconut_sentinel  #143 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("acc" not in _coconut_match_kwargs):  #143 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith("\\")):  #143 (line in Coconut source)
                        _coconut_match_set_name_acc = _coconut_match_args[0]  #143 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_args[1][1:]  #143 (line in Coconut source)
                        _coconut_match_set_name_gap = _coconut_match_temp_13  #143 (line in Coconut source)
                        if not _coconut_match_kwargs:  #143 (line in Coconut source)
                            _coconut_match_check_3 = True  #143 (line in Coconut source)
                if _coconut_match_check_3:  #143 (line in Coconut source)
                    acc = _coconut_match_set_name_acc  #143 (line in Coconut source)
                    gap = _coconut_match_set_name_gap  #143 (line in Coconut source)
                    if gap[:1].isspace():  #143 (line in Coconut source)

                        gap_end = gap.find("\\")  #144 (line in Coconut source)
                        if gap_end >= 0:  #145 (line in Coconut source)
                            try:  #145 (line in Coconut source)
                                _coconut_tre_check_0 = _read_string_body is _coconut_recursive_func_0  #145 (line in Coconut source)
                            except _coconut.NameError:  #145 (line in Coconut source)
                                _coconut_tre_check_0 = False  #145 (line in Coconut source)
                            if _coconut_tre_check_0:  #145 (line in Coconut source)
                                (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(acc, gap[gap_end + 1:])  #145 (line in Coconut source)
                                continue  #145 (line in Coconut source)
                            else:  #145 (line in Coconut source)
                                return _coconut_tail_call_of(_read_string_body)(acc, gap[gap_end + 1:])  #145 (line in Coconut source)
                        return []  #145 (line in Coconut source)
                    else:  #143 (line in Coconut source)
                        _coconut_match_check_3 = False  #143 (line in Coconut source)

            if not _coconut_match_check_3:  #146 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #146 (line in Coconut source)
                if TYPE_CHECKING:  #146 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #146 (line in Coconut source)
                    _coconut_match_set_name_acc = _coconut_sentinel  #146 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #146 (line in Coconut source)
                    acc = _coconut_sentinel  #146 (line in Coconut source)
                    rest = _coconut_sentinel  #146 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("rest" in _coconut_match_kwargs)):  #146 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("acc")  #146 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rest")  #146 (line in Coconut source)
                    _coconut_match_set_name_acc = _coconut_match_temp_14  #146 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_15  #146 (line in Coconut source)
                    if not _coconut_match_kwargs:  #146 (line in Coconut source)
                        _coconut_match_check_3 = True  #146 (line in Coconut source)
                if _coconut_match_check_3:  #146 (line in Coconut source)
                    acc = _coconut_match_set_name_acc  #146 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #146 (line in Coconut source)
                    if readLitChar(rest):  #146 (line in Coconut source)

                        [(c, after)] = readLitChar(rest)  #147 (line in Coconut source)
                        try:  #148 (line in Coconut source)
                            _coconut_tre_check_0 = _read_string_body is _coconut_recursive_func_0  #148 (line in Coconut source)
                        except _coconut.NameError:  #148 (line in Coconut source)
                            _coconut_tre_check_0 = False  #148 (line in Coconut source)
                        if _coconut_tre_check_0:  #148 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(acc + (c,), after)  #148 (line in Coconut source)
                            continue  #148 (line in Coconut source)
                        else:  #148 (line in Coconut source)
                            return _coconut_tail_call_of(_read_string_body)(acc + (c,), after)  #148 (line in Coconut source)

                    else:  #146 (line in Coconut source)
                        _coconut_match_check_3 = False  #146 (line in Coconut source)

            if not _coconut_match_check_3:  #149 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #149 (line in Coconut source)
                if TYPE_CHECKING:  #149 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #149 (line in Coconut source)
                if _coconut_match_args_len == 2:  #149 (line in Coconut source)
                    if not _coconut_match_kwargs:  #149 (line in Coconut source)
                        _coconut_match_check_3 = True  #149 (line in Coconut source)
                if _coconut_match_check_3:  #149 (line in Coconut source)

                    return []  #149 (line in Coconut source)


#: the digits of each base that a number literal can be written in

            if _coconut_match_check_3 is False:  #136 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _read_string_body:', _coconut_match_args)  #136 (line in Coconut source)
            return None  #136 (line in Coconut source)

    _coconut_recursive_func_0 = _read_string_body  #136 (line in Coconut source)



_base_digits: T.Dict[str, str] = {"x": "0123456789abcdefABCDEF", "o": "01234567", "b": "01"}  #153 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #153 (line in Coconut source)


if TYPE_CHECKING:  #156 (line in Coconut source)
    @_coconut_tco  #156 (line in Coconut source)
    def lex(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]:  #156 (line in Coconut source)
        """
    lex :: ReadS String
    -- lex reads a single Haskell token from the beginning of a string,
    --  skipping leading whitespace, as in the Haskell Report
    """  #156 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #156 (line in Coconut source)
else:  #156 (line in Coconut source)
    @_coconut_tco  #156 (line in Coconut source)
    @_coconut_match_params('0 s', {"s": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'})  #161 (line in Coconut source)
    def lex(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #156 (line in Coconut source)
        """
    lex :: ReadS String
    -- lex reads a single Haskell token from the beginning of a string,
    --  skipping leading whitespace, as in the Haskell Report
    """  #156 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #156 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #156 (line in Coconut source)
        while True:  #156 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #156 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #156 (line in Coconut source)

            if TYPE_CHECKING:  #156 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #156 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #156 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #156 (line in Coconut source)
            if not _coconut_match_check_4:  #163 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #163 (line in Coconut source)
                if TYPE_CHECKING:  #163 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_sentinel  #163 (line in Coconut source)
                    s = _coconut_sentinel  #163 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #163 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #163 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_16  #163 (line in Coconut source)
                    if not _coconut_match_kwargs:  #163 (line in Coconut source)
                        _coconut_match_check_4 = True  #163 (line in Coconut source)
                if _coconut_match_check_4:  #163 (line in Coconut source)
                    s = _coconut_match_set_name_s  #163 (line in Coconut source)
                    if s[:1].isspace():  #163 (line in Coconut source)

                        try:  #163 (line in Coconut source)
                            _coconut_tre_check_0 = lex is _coconut_recursive_func_1  #163 (line in Coconut source)
                        except _coconut.NameError:  #163 (line in Coconut source)
                            _coconut_tre_check_0 = False  #163 (line in Coconut source)
                        if _coconut_tre_check_0:  #163 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(s.lstrip())  #163 (line in Coconut source)
                            continue  #163 (line in Coconut source)
                        else:  #163 (line in Coconut source)
                            return _coconut_tail_call_of(lex)(s.lstrip())  #163 (line in Coconut source)

                    else:  #163 (line in Coconut source)
                        _coconut_match_check_4 = False  #163 (line in Coconut source)

            if not _coconut_match_check_4:  #164 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #164 (line in Coconut source)
                if TYPE_CHECKING:  #164 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #164 (line in Coconut source)
                if _coconut_match_args_len == 1:  #164 (line in Coconut source)
                    if _coconut_match_args[0] == "":  #164 (line in Coconut source)
                        if not _coconut_match_kwargs:  #164 (line in Coconut source)
                            _coconut_match_check_4 = True  #164 (line in Coconut source)
                if _coconut_match_check_4:  #164 (line in Coconut source)

                    return [("", ""),]  #164 (line in Coconut source)

            if not _coconut_match_check_4:  #165 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #165 (line in Coconut source)
                if TYPE_CHECKING:  #165 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #165 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #165 (line in Coconut source)
                    rest = _coconut_sentinel  #165 (line in Coconut source)
                if _coconut_match_args_len == 1:  #165 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("'")):  #165 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_args[0][1:]  #165 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_17  #165 (line in Coconut source)
                        if not _coconut_match_kwargs:  #165 (line in Coconut source)
                            _coconut_match_check_4 = True  #165 (line in Coconut source)
                if _coconut_match_check_4:  #165 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #165 (line in Coconut source)

                    return [("'" + ch + "'", t[1:])  #166 (line in Coconut source)
                        for ch, t in lexLitChar(rest)  #167 (line in Coconut source)
                        if ch != "'" and t[:1] == "'"]  #168 (line in Coconut source)

            if not _coconut_match_check_4:  #170 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #170 (line in Coconut source)
                if TYPE_CHECKING:  #170 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #170 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #170 (line in Coconut source)
                    rest = _coconut_sentinel  #170 (line in Coconut source)
                if _coconut_match_args_len == 1:  #170 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith('"')):  #170 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_args[0][1:]  #170 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_18  #170 (line in Coconut source)
                        if not _coconut_match_kwargs:  #170 (line in Coconut source)
                            _coconut_match_check_4 = True  #170 (line in Coconut source)
                if _coconut_match_check_4:  #170 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #170 (line in Coconut source)

                    return [('"' + rest[:len(rest) - len(t)], t) for _, t in _read_string_body((), rest)]  #170 (line in Coconut source)

            if not _coconut_match_check_4:  #171 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #171 (line in Coconut source)
                if TYPE_CHECKING:  #171 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #171 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_sentinel  #171 (line in Coconut source)
                    s = _coconut_sentinel  #171 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #171 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #171 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_19  #171 (line in Coconut source)
                    if not _coconut_match_kwargs:  #171 (line in Coconut source)
                        _coconut_match_check_4 = True  #171 (line in Coconut source)
                if _coconut_match_check_4:  #171 (line in Coconut source)
                    s = _coconut_match_set_name_s  #171 (line in Coconut source)
                    if s[0] in _single_chars:  #171 (line in Coconut source)

                        return [(s[0], s[1:]),]  #171 (line in Coconut source)
                    else:  #171 (line in Coconut source)
                        _coconut_match_check_4 = False  #171 (line in Coconut source)

            if not _coconut_match_check_4:  #172 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #172 (line in Coconut source)
                if TYPE_CHECKING:  #172 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #172 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_sentinel  #172 (line in Coconut source)
                    s = _coconut_sentinel  #172 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #172 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #172 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_20  #172 (line in Coconut source)
                    if not _coconut_match_kwargs:  #172 (line in Coconut source)
                        _coconut_match_check_4 = True  #172 (line in Coconut source)
                if _coconut_match_check_4:  #172 (line in Coconut source)
                    s = _coconut_match_set_name_s  #172 (line in Coconut source)
                    if s[0] in _symbol_chars:  #172 (line in Coconut source)

                        return [_span(lambda x: x in _symbol_chars, s),]  #172 (line in Coconut source)
                    else:  #172 (line in Coconut source)
                        _coconut_match_check_4 = False  #172 (line in Coconut source)

            if not _coconut_match_check_4:  #173 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #173 (line in Coconut source)
                if TYPE_CHECKING:  #173 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #173 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_sentinel  #173 (line in Coconut source)
                    s = _coconut_sentinel  #173 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #173 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #173 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_21  #173 (line in Coconut source)
                    if not _coconut_match_kwargs:  #173 (line in Coconut source)
                        _coconut_match_check_4 = True  #173 (line in Coconut source)
                if _coconut_match_check_4:  #173 (line in Coconut source)
                    s = _coconut_match_set_name_s  #173 (line in Coconut source)
                    if s[0].isalpha():  #173 (line in Coconut source)

                        return [_span(_is_id_char, s),]  #173 (line in Coconut source)
                    else:  #173 (line in Coconut source)
                        _coconut_match_check_4 = False  #173 (line in Coconut source)

            if not _coconut_match_check_4:  #174 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #174 (line in Coconut source)
                if TYPE_CHECKING:  #174 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #174 (line in Coconut source)
                    _coconut_match_set_name_based = _coconut_sentinel  #174 (line in Coconut source)
                    based = _coconut_sentinel  #174 (line in Coconut source)
                if _coconut_match_args_len == 1:  #174 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("0")):  #174 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_args[0][1:]  #174 (line in Coconut source)
                        _coconut_match_set_name_based = _coconut_match_temp_22  #174 (line in Coconut source)
                        if not _coconut_match_kwargs:  #174 (line in Coconut source)
                            _coconut_match_check_4 = True  #174 (line in Coconut source)
                if _coconut_match_check_4:  #174 (line in Coconut source)
                    based = _coconut_match_set_name_based  #174 (line in Coconut source)
                    if based[:1].lower() in _base_digits and based[1:2] and based[1] in _base_digits[based[0].lower()]:  #175 (line in Coconut source)

                        _coconut_where_ds_2, _coconut_where_rest_2 = _span(lambda x: x in _base_digits[based[0].lower()], based[1:])  #178 (line in Coconut source)
                        return [("0" + based[0] + _coconut_where_ds_2, _coconut_where_rest_2),]  #177 (line in Coconut source)

                    else:  #175 (line in Coconut source)
                        _coconut_match_check_4 = False  #174 (line in Coconut source)

            if not _coconut_match_check_4:  #179 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #179 (line in Coconut source)
                if TYPE_CHECKING:  #179 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #179 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_sentinel  #179 (line in Coconut source)
                    s = _coconut_sentinel  #179 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #179 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #179 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_23  #179 (line in Coconut source)
                    if not _coconut_match_kwargs:  #179 (line in Coconut source)
                        _coconut_match_check_4 = True  #179 (line in Coconut source)
                if _coconut_match_check_4:  #179 (line in Coconut source)
                    s = _coconut_match_set_name_s  #179 (line in Coconut source)
                    if s[0].isdigit():  #179 (line in Coconut source)

                        _coconut_where_ds_3, _coconut_where_t_0 = _span(((lambda _coconut_obj: _coconut_obj.isdigit()) if TYPE_CHECKING else _coconut.operator.methodcaller("isdigit")), s)  #181 (line in Coconut source)
                        return [(_coconut_where_ds_3 + fe, u) for fe, u in _lex_frac_exp(_coconut_where_t_0)]  #180 (line in Coconut source)

                    else:  #179 (line in Coconut source)
                        _coconut_match_check_4 = False  #179 (line in Coconut source)

            if not _coconut_match_check_4:  #182 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #182 (line in Coconut source)
                if TYPE_CHECKING:  #182 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #182 (line in Coconut source)
                if _coconut_match_args_len == 1:  #182 (line in Coconut source)
                    if not _coconut_match_kwargs:  #182 (line in Coconut source)
                        _coconut_match_check_4 = True  #182 (line in Coconut source)
                if _coconut_match_check_4:  #182 (line in Coconut source)

                    return []  #182 (line in Coconut source)


# Parsing:



            if _coconut_match_check_4 is False:  #156 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def lex:', _coconut_match_args)  #156 (line in Coconut source)
            return None  #156 (line in Coconut source)

    _coconut_recursive_func_1 = lex  #156 (line in Coconut source)



def _expect(token: str, s: str) -> _coconut.typing.Optional[str]:  #188 (line in Coconut source)
    """The rest of s after token, if token comes next."""  #189 (line in Coconut source)
    _coconut_match_to_0 = lex(s)  #190 (line in Coconut source)
    _coconut_match_check_5 = False  #190 (line in Coconut source)
    if TYPE_CHECKING:  #190 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #190 (line in Coconut source)
        rest = _coconut_sentinel  #190 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_to_0) == 1):  #190 (line in Coconut source)
        _coconut_match_temp_24 = _coconut_match_to_0[0]  #190 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_24) == 2) and (_coconut_match_temp_24[0] == token):  #190 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_24[1]  #190 (line in Coconut source)
            _coconut_match_check_5 = True  #190 (line in Coconut source)
    if _coconut_match_check_5:  #190 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #190 (line in Coconut source)
    if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)):  #190 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'match [(==token, rest)] in lex(s):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #190 (line in Coconut source)
    if _coconut_match_check_5:  #190 (line in Coconut source)
        return rest  #191 (line in Coconut source)
    return None  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expect)  #188 (line in Coconut source)


def _after(tokens: _coconut.typing.Iterable[str], s: str) -> _coconut.typing.Sequence[str]:  #195 (line in Coconut source)
    """The rest of s after tokens, if they come next (as a list of zero or one strs)."""  #196 (line in Coconut source)
    return reduce(lambda rests, token: [u for t in rests for u in (_expect(token, t),) if u is not None], tokens, [s,])  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after)  #195 (line in Coconut source)


if TYPE_CHECKING:  #200 (line in Coconut source)
    def _read_number_token(token: str) -> T.Any:  #200 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #200 (line in Coconut source)
else:  #200 (line in Coconut source)
    @_coconut_match_params('0 token', {"token": 'str', "return": 'T.Any'})  #200 (line in Coconut source)
    def _read_number_token(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #200 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #200 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #200 (line in Coconut source)

        if TYPE_CHECKING:  #200 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #200 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #200 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #200 (line in Coconut source)
        if not _coconut_match_check_6:  #202 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #202 (line in Coconut source)
            if TYPE_CHECKING:  #202 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_sentinel  #202 (line in Coconut source)
                token = _coconut_sentinel  #202 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("token" in _coconut_match_kwargs)):  #202 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("token")  #202 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_25  #202 (line in Coconut source)
                if not _coconut_match_kwargs:  #202 (line in Coconut source)
                    _coconut_match_check_6 = True  #202 (line in Coconut source)
            if _coconut_match_check_6:  #202 (line in Coconut source)
                token = _coconut_match_set_name_token  #202 (line in Coconut source)
                if token[:2].lower() in ("0x", "0o", "0b"):  #202 (line in Coconut source)

                    return int(token, 0)  #202 (line in Coconut source)
                else:  #202 (line in Coconut source)
                    _coconut_match_check_6 = False  #202 (line in Coconut source)

        if not _coconut_match_check_6:  #203 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #203 (line in Coconut source)
            if TYPE_CHECKING:  #203 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #203 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_sentinel  #203 (line in Coconut source)
                token = _coconut_sentinel  #203 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("token" in _coconut_match_kwargs)):  #203 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("token")  #203 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_26  #203 (line in Coconut source)
                if not _coconut_match_kwargs:  #203 (line in Coconut source)
                    _coconut_match_check_6 = True  #203 (line in Coconut source)
            if _coconut_match_check_6:  #203 (line in Coconut source)
                token = _coconut_match_set_name_token  #203 (line in Coconut source)
                if any((c in token for c in ".eE")):  #203 (line in Coconut source)

                    return float(token)  #203 (line in Coconut source)
                else:  #203 (line in Coconut source)
                    _coconut_match_check_6 = False  #203 (line in Coconut source)

        if not _coconut_match_check_6:  #204 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #204 (line in Coconut source)
            if TYPE_CHECKING:  #204 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #204 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_sentinel  #204 (line in Coconut source)
                token = _coconut_sentinel  #204 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("token" in _coconut_match_kwargs)):  #204 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("token")  #204 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_27  #204 (line in Coconut source)
                if not _coconut_match_kwargs:  #204 (line in Coconut source)
                    _coconut_match_check_6 = True  #204 (line in Coconut source)
            if _coconut_match_check_6:  #204 (line in Coconut source)
                token = _coconut_match_set_name_token  #204 (line in Coconut source)

                return int(token)  #204 (line in Coconut source)



        if _coconut_match_check_6 is False:  #200 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_number_token:', _coconut_match_args)  #200 (line in Coconut source)




if TYPE_CHECKING:  #207 (line in Coconut source)
    @_coconut_tco  #207 (line in Coconut source)
    def _read_items(close: str, states: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], str])], done: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]:  #207 (line in Coconut source)
        """
    Read the rest of comma-separated sequences up to close: states holds the
    partial parses (items so far, rest of the input), and done the complete
    ones. Tail-recursive, so long lists don't overflow the stack.
    """  #207 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #207 (line in Coconut source)
else:  #207 (line in Coconut source)
    @_coconut_tco  #207 (line in Coconut source)
    @_coconut_match_params('0 close, states, done', {"close": 'str', "states": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Tuple[T.Any, ...], str])]', "done": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]'})  #212 (line in Coconut source)
    def _read_items(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #207 (line in Coconut source)
        """
    Read the rest of comma-separated sequences up to close: states holds the
    partial parses (items so far, rest of the input), and done the complete
    ones. Tail-recursive, so long lists don't overflow the stack.
    """  #207 (line in Coconut source)
        def _coconut_mock_2(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #207 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #207 (line in Coconut source)
        while True:  #207 (line in Coconut source)

            _coconut_match_check_7 = False  # type: _coconut.bool  #207 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #207 (line in Coconut source)

            if TYPE_CHECKING:  #207 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #207 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #207 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #207 (line in Coconut source)
            if not _coconut_match_check_7:  #214 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #214 (line in Coconut source)
                if TYPE_CHECKING:  #214 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_sentinel  #214 (line in Coconut source)
                    done = _coconut_sentinel  #214 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #214 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[1]  #214 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #214 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list) or _coconut.isinstance(_coconut_match_temp_28, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_28) == 0):  #214 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_29  #214 (line in Coconut source)
                        if not _coconut_match_kwargs:  #214 (line in Coconut source)
                            _coconut_match_check_7 = True  #214 (line in Coconut source)
                if _coconut_match_check_7:  #214 (line in Coconut source)
                    done = _coconut_match_set_name_done  #214 (line in Coconut source)
                    if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_28, _coconut.str_like_types)):  #214 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _read_items:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #214 (line in Coconut source)

                    return done  #214 (line in Coconut source)

            if not _coconut_match_check_7:  #215 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #215 (line in Coconut source)
                if TYPE_CHECKING:  #215 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #215 (line in Coconut source)
                    _coconut_match_set_name_close = _coconut_sentinel  #215 (line in Coconut source)
                    _coconut_match_set_name_states = _coconut_sentinel  #215 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_sentinel  #215 (line in Coconut source)
                    close = _coconut_sentinel  #215 (line in Coconut source)
                    states = _coconut_sentinel  #215 (line in Coconut source)
                    done = _coconut_sentinel  #215 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("close" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("states" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #215 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("close")  #215 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("states")  #215 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #215 (line in Coconut source)
                    _coconut_match_set_name_close = _coconut_match_temp_30  #215 (line in Coconut source)
                    _coconut_match_set_name_states = _coconut_match_temp_31  #215 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_temp_32  #215 (line in Coconut source)
                    if not _coconut_match_kwargs:  #215 (line in Coconut source)
                        _coconut_match_check_7 = True  #215 (line in Coconut source)
                if _coconut_match_check_7:  #215 (line in Coconut source)
                    close = _coconut_match_set_name_close  #215 (line in Coconut source)
                    states = _coconut_match_set_name_states  #215 (line in Coconut source)
                    done = _coconut_match_set_name_done  #215 (line in Coconut source)

                    try:  #215 (line in Coconut source)
                        _coconut_tre_check_0 = _read_items is _coconut_recursive_func_2  #215 (line in Coconut source)
                    except _coconut.NameError:  #215 (line in Coconut source)
                        _coconut_tre_check_0 = False  #215 (line in Coconut source)
                    if _coconut_tre_check_0:  #215 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_2(close,  #215 (line in Coconut source)
                            [(acc + (x,), u) for acc, t in states for v in _after([",",], t) for x, u in readsPrec(0, v)],  #217 (line in Coconut source)
                            list(done) + [(list(acc), end) for acc, t in states for end in _after([close,], t)])  #218 (line in Coconut source)
                        continue  #215 (line in Coconut source)
                    else:  #215 (line in Coconut source)
                        return _coconut_tail_call_of(_read_items)(  #215 (line in Coconut source)
                            close,  #216 (line in Coconut source)
                            [(acc + (x,), u) for acc, t in states for v in _after([",",], t) for x, u in readsPrec(0, v)],  #217 (line in Coconut source)
                            list(done) + [(list(acc), end) for acc, t in states for end in _after([close,], t)])  #218 (line in Coconut source)




            if _coconut_match_check_7 is False:  #207 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _read_items:', _coconut_match_args)  #207 (line in Coconut source)
            return None  #207 (line in Coconut source)

    _coconut_recursive_func_2 = _read_items  #207 (line in Coconut source)



@_coconut_tco  #222 (line in Coconut source)
def _read_sequence(close: str, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]:  #222 (line in Coconut source)
    """Read a comma-separated sequence up to close (after the opening bracket)."""  #223 (line in Coconut source)
    if TYPE_CHECKING:  #224 (line in Coconut source)
        return [([], end) for end in _after([close,], s)] or _read_items(close, [((x,), t) for x, t in readsPrec(0, s)], [])  #224 (line in Coconut source)
    else:  #224 (line in Coconut source)
        _coconut_tail_operand_0 = [([], end) for end in _after([close,], s)]  #224 (line in Coconut source)
        if _coconut_tail_operand_0:  #224 (line in Coconut source)
            return _coconut_tail_operand_0  #224 (line in Coconut source)
        return _coconut_tail_call_of(_read_items)(close, [((x,), t) for x, t in readsPrec(0, s)], [])  #224 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_sequence)  #222 (line in Coconut source)


if TYPE_CHECKING:  #227 (line in Coconut source)
    def _read_constructor_args(con: T.Any, acc: T.Tuple[T.Any, ...], s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #227 (line in Coconut source)
        """Read the rest of a constructor's arguments (after the ones in acc)."""  #227 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #227 (line in Coconut source)
else:  #227 (line in Coconut source)
    @_coconut_match_params('0 con, acc, s', {"con": 'T.Any', "acc": 'T.Tuple[T.Any, ...]', "s": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #227 (line in Coconut source)
    def _read_constructor_args(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #227 (line in Coconut source)
        """Read the rest of a constructor's arguments (after the ones in acc)."""  #227 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #227 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #227 (line in Coconut source)

        if TYPE_CHECKING:  #227 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #227 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #227 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #227 (line in Coconut source)
        if not _coconut_match_check_8:  #230 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #230 (line in Coconut source)
            if TYPE_CHECKING:  #230 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_sentinel  #230 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #230 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #230 (line in Coconut source)
                con = _coconut_sentinel  #230 (line in Coconut source)
                acc = _coconut_sentinel  #230 (line in Coconut source)
                s = _coconut_sentinel  #230 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #230 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("con")  #230 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("acc")  #230 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #230 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_33  #230 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_34  #230 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_35  #230 (line in Coconut source)
                if not _coconut_match_kwargs:  #230 (line in Coconut source)
                    _coconut_match_check_8 = True  #230 (line in Coconut source)
            if _coconut_match_check_8:  #230 (line in Coconut source)
                con = _coconut_match_set_name_con  #230 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #230 (line in Coconut source)
                s = _coconut_match_set_name_s  #230 (line in Coconut source)
                if len(acc) == len(con._fields):  #230 (line in Coconut source)

                    return [(con(*acc), s),]  #230 (line in Coconut source)
                else:  #230 (line in Coconut source)
                    _coconut_match_check_8 = False  #230 (line in Coconut source)

        if not _coconut_match_check_8:  #231 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #231 (line in Coconut source)
            if TYPE_CHECKING:  #231 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #231 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_sentinel  #231 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #231 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #231 (line in Coconut source)
                con = _coconut_sentinel  #231 (line in Coconut source)
                acc = _coconut_sentinel  #231 (line in Coconut source)
                s = _coconut_sentinel  #231 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #231 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("con")  #231 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("acc")  #231 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #231 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_36  #231 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_37  #231 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_38  #231 (line in Coconut source)
                if not _coconut_match_kwargs:  #231 (line in Coconut source)
                    _coconut_match_check_8 = True  #231 (line in Coconut source)
            if _coconut_match_check_8:  #231 (line in Coconut source)
                con = _coconut_match_set_name_con  #231 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #231 (line in Coconut source)
                s = _coconut_match_set_name_s  #231 (line in Coconut source)

                return [r for x, t in readsPrec(11, s) for r in _read_constructor_args(con, acc + (x,), t)]  #231 (line in Coconut source)



        if _coconut_match_check_8 is False:  #227 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_constructor_args:', _coconut_match_args)  #227 (line in Coconut source)




if TYPE_CHECKING:  #234 (line in Coconut source)
    def _read_record(con: T.Any, acc: T.Tuple[T.Any, ...], s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #234 (line in Coconut source)
        """Read the rest of the {field = value, ...} part of record syntax (after the fields in acc)."""  #234 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #234 (line in Coconut source)
else:  #234 (line in Coconut source)
    @_coconut_match_params('0 con, acc, s', {"con": 'T.Any', "acc": 'T.Tuple[T.Any, ...]', "s": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #234 (line in Coconut source)
    def _read_record(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #234 (line in Coconut source)
        """Read the rest of the {field = value, ...} part of record syntax (after the fields in acc)."""  #234 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #234 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #234 (line in Coconut source)

        if TYPE_CHECKING:  #234 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #234 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #234 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #234 (line in Coconut source)
        if not _coconut_match_check_9:  #237 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #237 (line in Coconut source)
            if TYPE_CHECKING:  #237 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_sentinel  #237 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #237 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #237 (line in Coconut source)
                con = _coconut_sentinel  #237 (line in Coconut source)
                acc = _coconut_sentinel  #237 (line in Coconut source)
                s = _coconut_sentinel  #237 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #237 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("con")  #237 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("acc")  #237 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #237 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_39  #237 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_40  #237 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_41  #237 (line in Coconut source)
                if not _coconut_match_kwargs:  #237 (line in Coconut source)
                    _coconut_match_check_9 = True  #237 (line in Coconut source)
            if _coconut_match_check_9:  #237 (line in Coconut source)
                con = _coconut_match_set_name_con  #237 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #237 (line in Coconut source)
                s = _coconut_match_set_name_s  #237 (line in Coconut source)
                if len(acc) == len(con._fields):  #237 (line in Coconut source)

                    return [(con(*acc), t) for t in _after(["}",], s)]  #237 (line in Coconut source)
                else:  #237 (line in Coconut source)
                    _coconut_match_check_9 = False  #237 (line in Coconut source)

        if not _coconut_match_check_9:  #238 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #238 (line in Coconut source)
            if TYPE_CHECKING:  #238 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #238 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_sentinel  #238 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #238 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #238 (line in Coconut source)
                con = _coconut_sentinel  #238 (line in Coconut source)
                acc = _coconut_sentinel  #238 (line in Coconut source)
                s = _coconut_sentinel  #238 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("acc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #238 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("con")  #238 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("acc")  #238 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #238 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_42  #238 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_match_temp_43  #238 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_44  #238 (line in Coconut source)
                if not _coconut_match_kwargs:  #238 (line in Coconut source)
                    _coconut_match_check_9 = True  #238 (line in Coconut source)
            if _coconut_match_check_9:  #238 (line in Coconut source)
                con = _coconut_match_set_name_con  #238 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #238 (line in Coconut source)
                s = _coconut_match_set_name_s  #238 (line in Coconut source)

                return [r  #239 (line in Coconut source)
                    for t in _after(["," if acc else "{", con._fields[len(acc)], "="], s)  #240 (line in Coconut source)
                    for x, u in readsPrec(0, t)  #241 (line in Coconut source)
                    for r in _read_record(con, acc + (x,), u)]  #242 (line in Coconut source)



        if _coconut_match_check_9 is False:  #234 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_record:', _coconut_match_args)  #234 (line in Coconut source)




if TYPE_CHECKING:  #246 (line in Coconut source)
    @_coconut_tco  #246 (line in Coconut source)
    def _read_constructor(d: int, con: T.Any, rest: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #246 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #246 (line in Coconut source)
else:  #246 (line in Coconut source)
    @_coconut_tco  #246 (line in Coconut source)
    @_coconut_match_params('0 d, con, rest', {"d": 'int', "con": 'T.Any', "rest": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #247 (line in Coconut source)
    def _read_constructor(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #246 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #246 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #246 (line in Coconut source)

        if TYPE_CHECKING:  #246 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #246 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #246 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #246 (line in Coconut source)
        if not _coconut_match_check_10:  #248 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #248 (line in Coconut source)
            if TYPE_CHECKING:  #248 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_sentinel  #248 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #248 (line in Coconut source)
                con = _coconut_sentinel  #248 (line in Coconut source)
                rest = _coconut_sentinel  #248 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #248 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("con")  #248 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #248 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_45  #248 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_46  #248 (line in Coconut source)
                if not _coconut_match_kwargs:  #248 (line in Coconut source)
                    _coconut_match_check_10 = True  #248 (line in Coconut source)
            if _coconut_match_check_10:  #248 (line in Coconut source)
                con = _coconut_match_set_name_con  #248 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #248 (line in Coconut source)
                if not con._fields:  #248 (line in Coconut source)

                    return [(con(), rest),]  #248 (line in Coconut source)
                else:  #248 (line in Coconut source)
                    _coconut_match_check_10 = False  #248 (line in Coconut source)

        if not _coconut_match_check_10:  #249 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #249 (line in Coconut source)
            if TYPE_CHECKING:  #249 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #249 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #249 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_sentinel  #249 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #249 (line in Coconut source)
                d = _coconut_sentinel  #249 (line in Coconut source)
                con = _coconut_sentinel  #249 (line in Coconut source)
                rest = _coconut_sentinel  #249 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("con" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #249 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #249 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("con")  #249 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #249 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_47  #249 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_48  #249 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_49  #249 (line in Coconut source)
                if not _coconut_match_kwargs:  #249 (line in Coconut source)
                    _coconut_match_check_10 = True  #249 (line in Coconut source)
            if _coconut_match_check_10:  #249 (line in Coconut source)
                d = _coconut_match_set_name_d  #249 (line in Coconut source)
                con = _coconut_match_set_name_con  #249 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #249 (line in Coconut source)
                if getattr(con, "__record_syntax__", False) and d <= 11:  #249 (line in Coconut source)

                    return _coconut_tail_call_of(_read_record)(con, (), rest)  #249 (line in Coconut source)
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
                _coconut_match_temp_50 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #250 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("con")  #250 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #250 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_50  #250 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_51  #250 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_52  #250 (line in Coconut source)
                if not _coconut_match_kwargs:  #250 (line in Coconut source)
                    _coconut_match_check_10 = True  #250 (line in Coconut source)
            if _coconut_match_check_10:  #250 (line in Coconut source)
                d = _coconut_match_set_name_d  #250 (line in Coconut source)
                con = _coconut_match_set_name_con  #250 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #250 (line in Coconut source)
                if d <= 10:  #250 (line in Coconut source)

                    return _coconut_tail_call_of(_read_constructor_args)(con, (), rest)  #250 (line in Coconut source)
                else:  #250 (line in Coconut source)
                    _coconut_match_check_10 = False  #250 (line in Coconut source)

        if not _coconut_match_check_10:  #251 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #251 (line in Coconut source)
            if TYPE_CHECKING:  #251 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #251 (line in Coconut source)
            if _coconut_match_args_len == 3:  #251 (line in Coconut source)
                if not _coconut_match_kwargs:  #251 (line in Coconut source)
                    _coconut_match_check_10 = True  #251 (line in Coconut source)
            if _coconut_match_check_10:  #251 (line in Coconut source)

                return []  #251 (line in Coconut source)



        if _coconut_match_check_10 is False:  #246 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_constructor:', _coconut_match_args)  #246 (line in Coconut source)




if TYPE_CHECKING:  #254 (line in Coconut source)
    @_coconut_tco  #254 (line in Coconut source)
    def _read_token(d: int, token: str, rest: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #254 (line in Coconut source)
        """Read the value that starts with token (with rest after it) at precedence d."""  #254 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #254 (line in Coconut source)
else:  #254 (line in Coconut source)
    @_coconut_tco  #254 (line in Coconut source)
    @_coconut_match_params('0 d, token, rest', {"d": 'int', "token": 'str', "rest": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #255 (line in Coconut source)
    def _read_token(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #254 (line in Coconut source)
        """Read the value that starts with token (with rest after it) at precedence d."""  #254 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #254 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #254 (line in Coconut source)

        if TYPE_CHECKING:  #254 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #254 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #254 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #254 (line in Coconut source)
        if not _coconut_match_check_11:  #257 (line in Coconut source)
            if _coconut_match_args_len == 3:  #257 (line in Coconut source)
                if _coconut_match_args[1] == "":  #257 (line in Coconut source)
                    if not _coconut_match_kwargs:  #257 (line in Coconut source)
                        _coconut_match_check_11 = True  #257 (line in Coconut source)
            if _coconut_match_check_11:  #257 (line in Coconut source)

                return []  #257 (line in Coconut source)

        if not _coconut_match_check_11:  #258 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #258 (line in Coconut source)
            if TYPE_CHECKING:  #258 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #258 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #258 (line in Coconut source)
                rest = _coconut_sentinel  #258 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #258 (line in Coconut source)
                if _coconut_match_args[1] == "(":  #258 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #258 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_53  #258 (line in Coconut source)
                    if not _coconut_match_kwargs:  #258 (line in Coconut source)
                        _coconut_match_check_11 = True  #258 (line in Coconut source)
            if _coconut_match_check_11:  #258 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #258 (line in Coconut source)

                return [(items[0] if len(items) == 1 else tuple(items), t) for items, t in _read_sequence(")", rest)]  #259 (line in Coconut source)

        if not _coconut_match_check_11:  #261 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #261 (line in Coconut source)
            if TYPE_CHECKING:  #261 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #261 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #261 (line in Coconut source)
                rest = _coconut_sentinel  #261 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #261 (line in Coconut source)
                if _coconut_match_args[1] == "[":  #261 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #261 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_54  #261 (line in Coconut source)
                    if not _coconut_match_kwargs:  #261 (line in Coconut source)
                        _coconut_match_check_11 = True  #261 (line in Coconut source)
            if _coconut_match_check_11:  #261 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #261 (line in Coconut source)

                return _coconut_tail_call_of(_read_sequence)("]", rest)  #261 (line in Coconut source)

        if not _coconut_match_check_11:  #262 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #262 (line in Coconut source)
            if TYPE_CHECKING:  #262 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #262 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_sentinel  #262 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #262 (line in Coconut source)
                token = _coconut_sentinel  #262 (line in Coconut source)
                rest = _coconut_sentinel  #262 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("token" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #262 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("token")  #262 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #262 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_55  #262 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_56  #262 (line in Coconut source)
                if not _coconut_match_kwargs:  #262 (line in Coconut source)
                    _coconut_match_check_11 = True  #262 (line in Coconut source)
            if _coconut_match_check_11:  #262 (line in Coconut source)
                token = _coconut_match_set_name_token  #262 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #262 (line in Coconut source)
                if token[0].isdigit():  #262 (line in Coconut source)

                    return [(_read_number_token(token), rest),]  #262 (line in Coconut source)
                else:  #262 (line in Coconut source)
                    _coconut_match_check_11 = False  #262 (line in Coconut source)

        if not _coconut_match_check_11:  #263 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #263 (line in Coconut source)
            if TYPE_CHECKING:  #263 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #263 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #263 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #263 (line in Coconut source)
                d = _coconut_sentinel  #263 (line in Coconut source)
                rest = _coconut_sentinel  #263 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("d" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #263 (line in Coconut source)
                if _coconut_match_args[1] == "-":  #263 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #263 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #263 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_57  #263 (line in Coconut source)
                    if not _coconut_match_kwargs:  #263 (line in Coconut source)
                        _coconut_match_check_11 = True  #263 (line in Coconut source)
            if _coconut_match_check_11:  #263 (line in Coconut source)
                d = _coconut_match_set_name_d  #263 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #263 (line in Coconut source)
                if d <= 6:  #263 (line in Coconut source)

                    return [(-x, t) for x, t in _read_atom(7, rest) if (isinstance)(x, (int, float, _Fraction))]  #263 (line in Coconut source)
                else:  #263 (line in Coconut source)
                    _coconut_match_check_11 = False  #263 (line in Coconut source)

        if not _coconut_match_check_11:  #264 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #264 (line in Coconut source)
            if TYPE_CHECKING:  #264 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #264 (line in Coconut source)
                _coconut_match_set_name_body = _coconut_sentinel  #264 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #264 (line in Coconut source)
                body = _coconut_sentinel  #264 (line in Coconut source)
                rest = _coconut_sentinel  #264 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #264 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith('"')):  #264 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #264 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_args[1][1:]  #264 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_58  #264 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_59  #264 (line in Coconut source)
                    if not _coconut_match_kwargs:  #264 (line in Coconut source)
                        _coconut_match_check_11 = True  #264 (line in Coconut source)
            if _coconut_match_check_11:  #264 (line in Coconut source)
                body = _coconut_match_set_name_body  #264 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #264 (line in Coconut source)

                return [(val, rest) for val, _ in _read_string_body((), body)]  #264 (line in Coconut source)

        if not _coconut_match_check_11:  #265 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #265 (line in Coconut source)
            if TYPE_CHECKING:  #265 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #265 (line in Coconut source)
                _coconut_match_set_name_body = _coconut_sentinel  #265 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #265 (line in Coconut source)
                body = _coconut_sentinel  #265 (line in Coconut source)
                rest = _coconut_sentinel  #265 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #265 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith("'")):  #265 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #265 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_args[1][1:]  #265 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_60  #265 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_61  #265 (line in Coconut source)
                    if not _coconut_match_kwargs:  #265 (line in Coconut source)
                        _coconut_match_check_11 = True  #265 (line in Coconut source)
            if _coconut_match_check_11:  #265 (line in Coconut source)
                body = _coconut_match_set_name_body  #265 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #265 (line in Coconut source)

                return [(c, rest) for c, _ in readLitChar(body[:-1])]  #265 (line in Coconut source)

        if not _coconut_match_check_11:  #266 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #266 (line in Coconut source)
            if TYPE_CHECKING:  #266 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #266 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_sentinel  #266 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #266 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_sentinel  #266 (line in Coconut source)
                token = _coconut_sentinel  #266 (line in Coconut source)
                rest = _coconut_sentinel  #266 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("token" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #266 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("token")  #266 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #266 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_62  #266 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_63  #266 (line in Coconut source)
                if not _coconut_match_kwargs:  #266 (line in Coconut source)
                    _coconut_match_check_11 = True  #266 (line in Coconut source)
            if _coconut_match_check_11:  #266 (line in Coconut source)
                _coconut_match_check_11 = False  #266 (line in Coconut source)
                if not _coconut_match_check_11:  #266 (line in Coconut source)
                    if _coconut_match_temp_62 == "True":  #266 (line in Coconut source)
                        _coconut_match_check_11 = True  #266 (line in Coconut source)

                if not _coconut_match_check_11:  #266 (line in Coconut source)
                    if _coconut_match_temp_62 == "False":  #266 (line in Coconut source)
                        _coconut_match_check_11 = True  #266 (line in Coconut source)


            if _coconut_match_check_11:  #266 (line in Coconut source)
                token = _coconut_match_set_name_token  #266 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #266 (line in Coconut source)

                return [(token == "True", rest),]  #266 (line in Coconut source)

        if not _coconut_match_check_11:  #267 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #267 (line in Coconut source)
            if TYPE_CHECKING:  #267 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #267 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #267 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #267 (line in Coconut source)
                d = _coconut_sentinel  #267 (line in Coconut source)
                rest = _coconut_sentinel  #267 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("d" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #267 (line in Coconut source)
                if _coconut_match_args[1] == "fromList":  #267 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #267 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #267 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_64  #267 (line in Coconut source)
                    if not _coconut_match_kwargs:  #267 (line in Coconut source)
                        _coconut_match_check_11 = True  #267 (line in Coconut source)
            if _coconut_match_check_11:  #267 (line in Coconut source)
                d = _coconut_match_set_name_d  #267 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #267 (line in Coconut source)
                if d <= 10:  #267 (line in Coconut source)

                    return [(dict(items) if all(((isinstance)(i, tuple) and len(i) == 2 for i in items)) else set(items), t)  #268 (line in Coconut source)
                        for items, t in readsPrec(11, rest)  #269 (line in Coconut source)
                        if (isinstance)(items, list)]  #270 (line in Coconut source)
                else:  #267 (line in Coconut source)
                    _coconut_match_check_11 = False  #267 (line in Coconut source)

        if not _coconut_match_check_11:  #272 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #272 (line in Coconut source)
            if TYPE_CHECKING:  #272 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #272 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_sentinel  #272 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #272 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_sentinel  #272 (line in Coconut source)
                token = _coconut_sentinel  #272 (line in Coconut source)
                rest = _coconut_sentinel  #272 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("token" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #272 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("token")  #272 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #272 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_65  #272 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_66  #272 (line in Coconut source)
                if not _coconut_match_kwargs:  #272 (line in Coconut source)
                    _coconut_match_check_11 = True  #272 (line in Coconut source)
            if _coconut_match_check_11:  #272 (line in Coconut source)
                _coconut_match_check_11 = False  #272 (line in Coconut source)
                if not _coconut_match_check_11:  #272 (line in Coconut source)
                    if _coconut_match_temp_65 == "NaN":  #272 (line in Coconut source)
                        _coconut_match_check_11 = True  #272 (line in Coconut source)

                if not _coconut_match_check_11:  #272 (line in Coconut source)
                    if _coconut_match_temp_65 == "Infinity":  #272 (line in Coconut source)
                        _coconut_match_check_11 = True  #272 (line in Coconut source)


            if _coconut_match_check_11:  #272 (line in Coconut source)
                token = _coconut_match_set_name_token  #272 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #272 (line in Coconut source)

                return [(float(token.lower().replace("infinity", "inf")), rest),]  #272 (line in Coconut source)

        if not _coconut_match_check_11:  #273 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #273 (line in Coconut source)
            if TYPE_CHECKING:  #273 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #273 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #273 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_sentinel  #273 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #273 (line in Coconut source)
                d = _coconut_sentinel  #273 (line in Coconut source)
                token = _coconut_sentinel  #273 (line in Coconut source)
                rest = _coconut_sentinel  #273 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("token" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rest" in _coconut_match_kwargs)):  #273 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #273 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("token")  #273 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rest")  #273 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_67  #273 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_temp_68  #273 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_69  #273 (line in Coconut source)
                if not _coconut_match_kwargs:  #273 (line in Coconut source)
                    _coconut_match_check_11 = True  #273 (line in Coconut source)
            if _coconut_match_check_11:  #273 (line in Coconut source)
                d = _coconut_match_set_name_d  #273 (line in Coconut source)
                token = _coconut_match_set_name_token  #273 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #273 (line in Coconut source)

                return next(filter(bool, (  #273 (line in Coconut source)
                    [r for con in cons for r in _read_constructor(d, con, rest)] for cons in _constructors_named(token))), [])  #274 (line in Coconut source)



        if _coconut_match_check_11 is False:  #254 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_token:', _coconut_match_args)  #254 (line in Coconut source)




def _read_atom(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #278 (line in Coconut source)
    return [r for token, rest in lex(s) for r in _read_token(d, token, rest)]  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_atom)  #278 (line in Coconut source)


if TYPE_CHECKING:  #282 (line in Coconut source)
    def _read_operators(d: int, x: T.Any, t: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #282 (line in Coconut source)
        """Read any operators (%, :+, and infix constructors) that follow x."""  #282 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #282 (line in Coconut source)
else:  #282 (line in Coconut source)
    @_coconut_match_params('0 d, x, t', {"d": 'int', "x": 'T.Any', "t": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #282 (line in Coconut source)
    def _read_operators(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #282 (line in Coconut source)
        """Read any operators (%, :+, and infix constructors) that follow x."""  #282 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #282 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #282 (line in Coconut source)

        if TYPE_CHECKING:  #282 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #282 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #282 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #282 (line in Coconut source)
        if not _coconut_match_check_12:  #285 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #285 (line in Coconut source)
            if TYPE_CHECKING:  #285 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #285 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #285 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #285 (line in Coconut source)
                d = _coconut_sentinel  #285 (line in Coconut source)
                x = _coconut_sentinel  #285 (line in Coconut source)
                t = _coconut_sentinel  #285 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("t" in _coconut_match_kwargs)):  #285 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #285 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #285 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t")  #285 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_70  #285 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_72  #285 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_71, int):  #285 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_71  #285 (line in Coconut source)
                    if not _coconut_match_kwargs:  #285 (line in Coconut source)
                        _coconut_match_check_12 = True  #285 (line in Coconut source)
            if _coconut_match_check_12:  #285 (line in Coconut source)
                d = _coconut_match_set_name_d  #285 (line in Coconut source)
                x = _coconut_match_set_name_x  #285 (line in Coconut source)
                t = _coconut_match_set_name_t  #285 (line in Coconut source)
                if d <= 7 and _after(["%",], t):  #285 (line in Coconut source)

                    return [(_Fraction(x, y), v) for u in _after(["%",], t) for y, v in _read_atom(8, u) if (isinstance)(y, int)]  #286 (line in Coconut source)
                else:  #285 (line in Coconut source)
                    _coconut_match_check_12 = False  #285 (line in Coconut source)

        if not _coconut_match_check_12:  #288 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #288 (line in Coconut source)
            if TYPE_CHECKING:  #288 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #288 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #288 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #288 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #288 (line in Coconut source)
                d = _coconut_sentinel  #288 (line in Coconut source)
                x = _coconut_sentinel  #288 (line in Coconut source)
                t = _coconut_sentinel  #288 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("t" in _coconut_match_kwargs)):  #288 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #288 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #288 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t")  #288 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_73  #288 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_75  #288 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_74, (int, float)):  #288 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_74  #288 (line in Coconut source)
                    if not _coconut_match_kwargs:  #288 (line in Coconut source)
                        _coconut_match_check_12 = True  #288 (line in Coconut source)
            if _coconut_match_check_12:  #288 (line in Coconut source)
                d = _coconut_match_set_name_d  #288 (line in Coconut source)
                x = _coconut_match_set_name_x  #288 (line in Coconut source)
                t = _coconut_match_set_name_t  #288 (line in Coconut source)
                if d <= 6 and _after([":+",], t):  #288 (line in Coconut source)

                    return [(complex(x, y), v) for u in _after([":+",], t) for y, v in readsPrec(7, u) if (isinstance)(y, (int, float))]  #289 (line in Coconut source)
                else:  #288 (line in Coconut source)
                    _coconut_match_check_12 = False  #288 (line in Coconut source)

        if not _coconut_match_check_12:  #291 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #291 (line in Coconut source)
            if TYPE_CHECKING:  #291 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #291 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #291 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #291 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #291 (line in Coconut source)
                d = _coconut_sentinel  #291 (line in Coconut source)
                x = _coconut_sentinel  #291 (line in Coconut source)
                t = _coconut_sentinel  #291 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("t" in _coconut_match_kwargs)):  #291 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #291 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #291 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t")  #291 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_76  #291 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_77  #291 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_78  #291 (line in Coconut source)
                if not _coconut_match_kwargs:  #291 (line in Coconut source)
                    _coconut_match_check_12 = True  #291 (line in Coconut source)
            if _coconut_match_check_12:  #291 (line in Coconut source)
                d = _coconut_match_set_name_d  #291 (line in Coconut source)
                x = _coconut_match_set_name_x  #291 (line in Coconut source)
                t = _coconut_match_set_name_t  #291 (line in Coconut source)

                return (next)((  #297 (line in Coconut source)
                    [(con(x, y), v) for u in after_op for y, v in readsPrec(prec + 1, u)]  #292 (line in Coconut source)
                    for op, (prec, con) in readable_infix_constructors.items()  #293 (line in Coconut source)
                    if d <= prec  #294 (line in Coconut source)
                    for after_op in (_after([op,], t),)  #295 (line in Coconut source)
                    if after_op), [(x, t),])  #296 (line in Coconut source)



        if _coconut_match_check_12 is False:  #282 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_operators:', _coconut_match_args)  #282 (line in Coconut source)




def readsPrec(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #300 (line in Coconut source)
    """
    readsPrec :: Read a => Int -> ReadS a
    -- d is the operator precedence of the enclosing context (0-11)
    """  #304 (line in Coconut source)
    return (  #305 (line in Coconut source)
        [r for x, t in _read_atom(d, s) for r in _read_operators(d, x, t)]  #306 (line in Coconut source)
        or [(x, v) for t in _after(["(",], s) for x, u in readsPrec(0, t) for v in _after([")",], u)])  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readsPrec)  #300 (line in Coconut source)


@_coconut_tco  #311 (line in Coconut source)
def reads(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #311 (line in Coconut source)
    """
    reads :: Read a => ReadS a
    """  #314 (line in Coconut source)
    return _coconut_tail_call_of(readsPrec)(0, s)  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reads)  #311 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #318 (line in Coconut source)

def readParen(mandatory: bool, g: ReadS[_coconut_typevar_A_1]) -> ReadS[_coconut_typevar_A_1]:  #318 (line in Coconut source)
    """
    readParen :: Bool -> ReadS a -> ReadS a
    -- readParen(True, g) reads what g reads inside of mandatory parentheses,
    --  and readParen(False, g) inside of optional ones
    """  #323 (line in Coconut source)

    def optional(r: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_1, str])]:  #325 (line in Coconut source)
        return list(g(r)) + list(mandatory_(r))  #326 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(optional, None, lambda: {"str": lambda: str, "_coconut": lambda: _coconut, "_coconut_typevar_A_1": lambda: _coconut_typevar_A_1})  #325 (line in Coconut source)


    def mandatory_(r: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_1, str])]:  #328 (line in Coconut source)
        return [(x, v) for s in _after(["(",], r) for x, t in optional(s) for v in _after([")",], t)]  #329 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(mandatory_, None, lambda: {"str": lambda: str, "_coconut": lambda: _coconut, "_coconut_typevar_A_1": lambda: _coconut_typevar_A_1})  #328 (line in Coconut source)


    return mandatory_ if mandatory else optional  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readParen)  #318 (line in Coconut source)


def readList(s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.List[T.Any], str])]:  #334 (line in Coconut source)
    """
    readList :: Read a => ReadS [a]
    """  #337 (line in Coconut source)
    return [r for r in reads(s) if (isinstance)(r[0], list)]  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readList)  #334 (line in Coconut source)


def _mismatch(x: T.Any, typ: T.Any) -> T.Never:  #341 (line in Coconut source)
    raise ValueError(f"Prelude.read: no parse (expected {getattr(typ, '__name__', typ)} but got {x!r})")  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mismatch)  #341 (line in Coconut source)


@_coconut_tco  #345 (line in Coconut source)
def _convert(x: T.Any, typ: T.Any) -> T.Any:  #345 (line in Coconut source)
    """What was read as x, as a typ."""  #346 (line in Coconut source)
    if typ is None:  #347 (line in Coconut source)
        return x  #348 (line in Coconut source)
    origin, args = type_parts(typ)  #349 (line in Coconut source)
    return _coconut_tail_call_of(_convert_to)(x, origin, args, typ)  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_convert)  #345 (line in Coconut source)


def _is_kind(origin: T.Any, kinds: T.Any) -> bool:  #353 (line in Coconut source)
    return (isinstance)(origin, type) and (issubclass)(origin, kinds)  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_kind)  #353 (line in Coconut source)


if TYPE_CHECKING:  #357 (line in Coconut source)
    @_coconut_tco  #357 (line in Coconut source)
    def _convert_to(x: T.Any, origin: T.Any, args: T.Tuple[T.Any, ...], typ: T.Any) -> T.Any:  #357 (line in Coconut source)
        """_convert, for a type with this origin and these arguments."""  #357 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #357 (line in Coconut source)
else:  #357 (line in Coconut source)
    @_coconut_tco  #357 (line in Coconut source)
    @_coconut_match_params('0 x, origin, args, typ', {"x": 'T.Any', "origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "typ": 'T.Any', "return": 'T.Any'})  #358 (line in Coconut source)
    def _convert_to(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #357 (line in Coconut source)
        """_convert, for a type with this origin and these arguments."""  #357 (line in Coconut source)
        def _coconut_mock_3(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #357 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #357 (line in Coconut source)
        while True:  #357 (line in Coconut source)

            _coconut_match_check_13 = False  # type: _coconut.bool  #357 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #357 (line in Coconut source)

            if TYPE_CHECKING:  #357 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #357 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #357 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #357 (line in Coconut source)
            if not _coconut_match_check_13:  #360 (line in Coconut source)
                if TYPE_CHECKING:  #360 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #360 (line in Coconut source)
                    x = _coconut_sentinel  #360 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs):  #360 (line in Coconut source)
                    if _coconut_match_args[1] == T.Any:  #360 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[0]  #360 (line in Coconut source)
                        if not _coconut_match_kwargs:  #360 (line in Coconut source)
                            _coconut_match_check_13 = True  #360 (line in Coconut source)
                if _coconut_match_check_13:  #360 (line in Coconut source)
                    x = _coconut_match_set_name_x  #360 (line in Coconut source)
# (going through repr takes a float as the number that was written)
                    return x  #360 (line in Coconut source)


            if not _coconut_match_check_13:  #362 (line in Coconut source)
                if TYPE_CHECKING:  #362 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #362 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #362 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_sentinel  #362 (line in Coconut source)
                    x = _coconut_sentinel  #362 (line in Coconut source)
                    origin = _coconut_sentinel  #362 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #362 (line in Coconut source)
                    if (isinstance)(_coconut_match_args[0], (int, float)):  #362 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[0]  #362 (line in Coconut source)
                        _coconut_match_set_name_origin = _coconut_match_args[1]  #362 (line in Coconut source)
                        if not _coconut_match_kwargs:  #362 (line in Coconut source)
                            _coconut_match_check_13 = True  #362 (line in Coconut source)
                if _coconut_match_check_13:  #362 (line in Coconut source)
                    x = _coconut_match_set_name_x  #362 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #362 (line in Coconut source)
                    if (defines)(origin, "__fromRational__"):  #362 (line in Coconut source)

                        return _coconut_tail_call_of(method(origin, "__fromRational__"))(_Fraction(repr(x)))  #363 (line in Coconut source)
                    else:  #362 (line in Coconut source)
                        _coconut_match_check_13 = False  #362 (line in Coconut source)

            if not _coconut_match_check_13:  #364 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #364 (line in Coconut source)
                if TYPE_CHECKING:  #364 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #364 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #364 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_sentinel  #364 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_sentinel  #364 (line in Coconut source)
                    x = _coconut_sentinel  #364 (line in Coconut source)
                    args = _coconut_sentinel  #364 (line in Coconut source)
                    typ = _coconut_sentinel  #364 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("x" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("typ" in _coconut_match_kwargs)):  #364 (line in Coconut source)
                    if _coconut_match_args[1] == T.Union:  #364 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[0]  #364 (line in Coconut source)
                        _coconut_match_temp_79 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #364 (line in Coconut source)
                        _coconut_match_temp_80 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("typ")  #364 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_79  #364 (line in Coconut source)
                        _coconut_match_set_name_typ = _coconut_match_temp_80  #364 (line in Coconut source)
                        if not _coconut_match_kwargs:  #364 (line in Coconut source)
                            _coconut_match_check_13 = True  #364 (line in Coconut source)
                if _coconut_match_check_13:  #364 (line in Coconut source)
                    x = _coconut_match_set_name_x  #364 (line in Coconut source)
                    args = _coconut_match_set_name_args  #364 (line in Coconut source)
                    typ = _coconut_match_set_name_typ  #364 (line in Coconut source)

                    return _coconut_tail_call_of(_convert_to_any)(x, args, typ)  #364 (line in Coconut source)

            if not _coconut_match_check_13:  #365 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #365 (line in Coconut source)
                if TYPE_CHECKING:  #365 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #365 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #365 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_sentinel  #365 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_sentinel  #365 (line in Coconut source)
                    x = _coconut_sentinel  #365 (line in Coconut source)
                    origin = _coconut_sentinel  #365 (line in Coconut source)
                    typ = _coconut_sentinel  #365 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("typ" in _coconut_match_kwargs)):  #365 (line in Coconut source)
                    if (isinstance)(_coconut_match_args[0], bool):  #365 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[0]  #365 (line in Coconut source)
                        _coconut_match_set_name_origin = _coconut_match_args[1]  #365 (line in Coconut source)
                        _coconut_match_temp_81 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("typ")  #365 (line in Coconut source)
                        _coconut_match_set_name_typ = _coconut_match_temp_81  #365 (line in Coconut source)
                        if not _coconut_match_kwargs:  #365 (line in Coconut source)
                            _coconut_match_check_13 = True  #365 (line in Coconut source)
                if _coconut_match_check_13:  #365 (line in Coconut source)
                    x = _coconut_match_set_name_x  #365 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #365 (line in Coconut source)
                    typ = _coconut_match_set_name_typ  #365 (line in Coconut source)
                    if origin in (int, float, complex):  #365 (line in Coconut source)

                        return _coconut_tail_call_of(_mismatch)(x, typ)  #365 (line in Coconut source)
                    else:  #365 (line in Coconut source)
                        _coconut_match_check_13 = False  #365 (line in Coconut source)

            if not _coconut_match_check_13:  #366 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #366 (line in Coconut source)
                if TYPE_CHECKING:  #366 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #366 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #366 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_sentinel  #366 (line in Coconut source)
                    x = _coconut_sentinel  #366 (line in Coconut source)
                    origin = _coconut_sentinel  #366 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #366 (line in Coconut source)
                    if (isinstance)(_coconut_match_args[0], int):  #366 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[0]  #366 (line in Coconut source)
                        _coconut_match_set_name_origin = _coconut_match_args[1]  #366 (line in Coconut source)
                        if not _coconut_match_kwargs:  #366 (line in Coconut source)
                            _coconut_match_check_13 = True  #366 (line in Coconut source)
                if _coconut_match_check_13:  #366 (line in Coconut source)
                    x = _coconut_match_set_name_x  #366 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #366 (line in Coconut source)
                    if _is_kind(origin, (float, _Fraction)):  #366 (line in Coconut source)

                        return _coconut_tail_call_of(origin)(x)  #366 (line in Coconut source)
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
                    if (isinstance)(_coconut_match_args[0], (int, float)):  #367 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[0]  #367 (line in Coconut source)
                        _coconut_match_set_name_origin = _coconut_match_args[1]  #367 (line in Coconut source)
                        if not _coconut_match_kwargs:  #367 (line in Coconut source)
                            _coconut_match_check_13 = True  #367 (line in Coconut source)
                if _coconut_match_check_13:  #367 (line in Coconut source)
                    x = _coconut_match_set_name_x  #367 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #367 (line in Coconut source)
                    if _is_kind(origin, complex):  #367 (line in Coconut source)
# Python has several types for what Haskell would write as a list
                        return _coconut_tail_call_of(complex)(x)  #367 (line in Coconut source)

                    else:  #367 (line in Coconut source)
                        _coconut_match_check_13 = False  #367 (line in Coconut source)

            if not _coconut_match_check_13:  #369 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #369 (line in Coconut source)
                if TYPE_CHECKING:  #369 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #369 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #369 (line in Coconut source)
                    _coconut_match_set_name_elem = _coconut_sentinel  #369 (line in Coconut source)
                    x = _coconut_sentinel  #369 (line in Coconut source)
                    elem = _coconut_sentinel  #369 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs):  #369 (line in Coconut source)
                    if ((isinstance)(_coconut_match_args[0], list)) and (_coconut_match_args[1] == tuple):  #369 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[0]  #369 (line in Coconut source)
                        _coconut_match_temp_82 = _coconut_match_args[2]  #369 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_82, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_82, _coconut.list) or _coconut.isinstance(_coconut_match_temp_82, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_82) == 2):  #369 (line in Coconut source)
                            _coconut_match_set_name_elem = _coconut_match_temp_82[0]  #369 (line in Coconut source)
                            if _coconut_match_temp_82[1] == ...:  #369 (line in Coconut source)
                                if not _coconut_match_kwargs:  #369 (line in Coconut source)
                                    _coconut_match_check_13 = True  #369 (line in Coconut source)
                if _coconut_match_check_13:  #369 (line in Coconut source)
                    x = _coconut_match_set_name_x  #369 (line in Coconut source)
                    elem = _coconut_match_set_name_elem  #369 (line in Coconut source)
                    if _coconut_match_check_13 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_82, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_82, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_82, _coconut.str_like_types)):  #369 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _convert_to:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #369 (line in Coconut source)

                    return tuple((_convert(y, elem) for y in x))  #369 (line in Coconut source)

            if not _coconut_match_check_13:  #370 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #370 (line in Coconut source)
                if TYPE_CHECKING:  #370 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #370 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #370 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_sentinel  #370 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_sentinel  #370 (line in Coconut source)
                    x = _coconut_sentinel  #370 (line in Coconut source)
                    args = _coconut_sentinel  #370 (line in Coconut source)
                    typ = _coconut_sentinel  #370 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("x" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("typ" in _coconut_match_kwargs)):  #370 (line in Coconut source)
                    if _coconut_match_args[1] == tuple:  #370 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[0]  #370 (line in Coconut source)
                        _coconut_match_temp_83 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #370 (line in Coconut source)
                        _coconut_match_temp_84 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("typ")  #370 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_83  #370 (line in Coconut source)
                        _coconut_match_set_name_typ = _coconut_match_temp_84  #370 (line in Coconut source)
                        if not _coconut_match_kwargs:  #370 (line in Coconut source)
                            _coconut_match_check_13 = True  #370 (line in Coconut source)
                if _coconut_match_check_13:  #370 (line in Coconut source)
                    x = _coconut_match_set_name_x  #370 (line in Coconut source)
                    args = _coconut_match_set_name_args  #370 (line in Coconut source)
                    typ = _coconut_match_set_name_typ  #370 (line in Coconut source)
                    if type(x) is tuple and args and args[-1] is not ...:  #370 (line in Coconut source)

                        if len(x) == len(args):  #371 (line in Coconut source)
                            return tuple(map(_convert, x, args))  #371 (line in Coconut source)
                        return _coconut_tail_call_of(_mismatch)(x, typ)  #371 (line in Coconut source)
                    else:  #370 (line in Coconut source)
                        _coconut_match_check_13 = False  #370 (line in Coconut source)

            if not _coconut_match_check_13:  #372 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #372 (line in Coconut source)
                if TYPE_CHECKING:  #372 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #372 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #372 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_sentinel  #372 (line in Coconut source)
                    _coconut_match_set_name_elem = _coconut_sentinel  #372 (line in Coconut source)
                    x = _coconut_sentinel  #372 (line in Coconut source)
                    origin = _coconut_sentinel  #372 (line in Coconut source)
                    elem = _coconut_sentinel  #372 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #372 (line in Coconut source)
                    if (isinstance)(_coconut_match_args[0], list):  #372 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[0]  #372 (line in Coconut source)
                        _coconut_match_set_name_origin = _coconut_match_args[1]  #372 (line in Coconut source)
                        _coconut_match_temp_85 = _coconut_match_args[2]  #372 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_85, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_85, _coconut.list) or _coconut.isinstance(_coconut_match_temp_85, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_85) == 1):  #372 (line in Coconut source)
                            _coconut_match_set_name_elem = _coconut_match_temp_85[0]  #372 (line in Coconut source)
                            if not _coconut_match_kwargs:  #372 (line in Coconut source)
                                _coconut_match_check_13 = True  #372 (line in Coconut source)
                if _coconut_match_check_13:  #372 (line in Coconut source)
                    x = _coconut_match_set_name_x  #372 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #372 (line in Coconut source)
                    elem = _coconut_match_set_name_elem  #372 (line in Coconut source)
                    if _is_kind(list, origin):  #372 (line in Coconut source)
                        if _coconut_match_check_13 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_85, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_85, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_85, _coconut.str_like_types)):  #372 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _convert_to:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #372 (line in Coconut source)
# (the items of a set of pairs look like those of a dict)
                        return [_convert(y, elem) for y in x]  #372 (line in Coconut source)

                    else:  #372 (line in Coconut source)
                        _coconut_match_check_13 = False  #372 (line in Coconut source)

            if not _coconut_match_check_13:  #374 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #374 (line in Coconut source)
                if TYPE_CHECKING:  #374 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #374 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #374 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_sentinel  #374 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_sentinel  #374 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_sentinel  #374 (line in Coconut source)
                    x = _coconut_sentinel  #374 (line in Coconut source)
                    origin = _coconut_sentinel  #374 (line in Coconut source)
                    args = _coconut_sentinel  #374 (line in Coconut source)
                    typ = _coconut_sentinel  #374 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("typ" in _coconut_match_kwargs)):  #374 (line in Coconut source)
                    _coconut_match_temp_86 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #374 (line in Coconut source)
                    _coconut_match_temp_87 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #374 (line in Coconut source)
                    _coconut_match_temp_88 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #374 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("typ")  #374 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_86, dict):  #374 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_86  #374 (line in Coconut source)
                        _coconut_match_set_name_origin = _coconut_match_temp_87  #374 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_88  #374 (line in Coconut source)
                        _coconut_match_set_name_typ = _coconut_match_temp_89  #374 (line in Coconut source)
                        if not _coconut_match_kwargs:  #374 (line in Coconut source)
                            _coconut_match_check_13 = True  #374 (line in Coconut source)
                if _coconut_match_check_13:  #374 (line in Coconut source)
                    x = _coconut_match_set_name_x  #374 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #374 (line in Coconut source)
                    args = _coconut_match_set_name_args  #374 (line in Coconut source)
                    typ = _coconut_match_set_name_typ  #374 (line in Coconut source)
                    if _is_kind(origin, _Set):  #374 (line in Coconut source)

                        try:  #375 (line in Coconut source)
                            _coconut_tre_check_0 = _convert_to is _coconut_recursive_func_3  #375 (line in Coconut source)
                        except _coconut.NameError:  #375 (line in Coconut source)
                            _coconut_tre_check_0 = False  #375 (line in Coconut source)
                        if _coconut_tre_check_0:  #375 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_3(set(x.items()), origin, args, typ)  #375 (line in Coconut source)
                            continue  #375 (line in Coconut source)
                        else:  #375 (line in Coconut source)
                            return _coconut_tail_call_of(_convert_to)(set(x.items()), origin, args, typ)  #375 (line in Coconut source)

                    else:  #374 (line in Coconut source)
                        _coconut_match_check_13 = False  #374 (line in Coconut source)

            if not _coconut_match_check_13:  #376 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #376 (line in Coconut source)
                if TYPE_CHECKING:  #376 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #376 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #376 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_sentinel  #376 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_sentinel  #376 (line in Coconut source)
                    x = _coconut_sentinel  #376 (line in Coconut source)
                    origin = _coconut_sentinel  #376 (line in Coconut source)
                    args = _coconut_sentinel  #376 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #376 (line in Coconut source)
                    if (isinstance)(_coconut_match_args[0], set):  #376 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[0]  #376 (line in Coconut source)
                        _coconut_match_set_name_origin = _coconut_match_args[1]  #376 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_args[2]  #376 (line in Coconut source)
                        if not _coconut_match_kwargs:  #376 (line in Coconut source)
                            _coconut_match_check_13 = True  #376 (line in Coconut source)
                if _coconut_match_check_13:  #376 (line in Coconut source)
                    x = _coconut_match_set_name_x  #376 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #376 (line in Coconut source)
                    args = _coconut_match_set_name_args  #376 (line in Coconut source)
                    if _is_kind(origin, _Set):  #376 (line in Coconut source)

                        return _coconut_tail_call_of(((frozenset if origin is frozenset else ident)))({_convert(y, elem) for y in x for elem in args or (None,)})  #377 (line in Coconut source)
                    else:  #376 (line in Coconut source)
                        _coconut_match_check_13 = False  #376 (line in Coconut source)

            if not _coconut_match_check_13:  #378 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #378 (line in Coconut source)
                if TYPE_CHECKING:  #378 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #378 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #378 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_sentinel  #378 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_sentinel  #378 (line in Coconut source)
                    x = _coconut_sentinel  #378 (line in Coconut source)
                    origin = _coconut_sentinel  #378 (line in Coconut source)
                    args = _coconut_sentinel  #378 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #378 (line in Coconut source)
                    if (isinstance)(_coconut_match_args[0], dict):  #378 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_args[0]  #378 (line in Coconut source)
                        _coconut_match_set_name_origin = _coconut_match_args[1]  #378 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_args[2]  #378 (line in Coconut source)
                        if not _coconut_match_kwargs:  #378 (line in Coconut source)
                            _coconut_match_check_13 = True  #378 (line in Coconut source)
                if _coconut_match_check_13:  #378 (line in Coconut source)
                    x = _coconut_match_set_name_x  #378 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #378 (line in Coconut source)
                    args = _coconut_match_set_name_args  #378 (line in Coconut source)
                    if _is_kind(origin, _Mapping):  #378 (line in Coconut source)

                        _coconut_where_key_0, _coconut_where_value_0 = args or (None, None)  #380 (line in Coconut source)
                        return _coconut_tail_call_of(((frozendict if origin is frozendict else ident)))({_convert(k, _coconut_where_key_0): _convert(v, _coconut_where_value_0) for k, v in x.items()})  #379 (line in Coconut source)

                    else:  #378 (line in Coconut source)
                        _coconut_match_check_13 = False  #378 (line in Coconut source)

            if not _coconut_match_check_13:  #381 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #381 (line in Coconut source)
                if TYPE_CHECKING:  #381 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #381 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #381 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_sentinel  #381 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_sentinel  #381 (line in Coconut source)
                    x = _coconut_sentinel  #381 (line in Coconut source)
                    origin = _coconut_sentinel  #381 (line in Coconut source)
                    args = _coconut_sentinel  #381 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #381 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #381 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #381 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[2]  #381 (line in Coconut source)
                    if not _coconut_match_kwargs:  #381 (line in Coconut source)
                        _coconut_match_check_13 = True  #381 (line in Coconut source)
                if _coconut_match_check_13:  #381 (line in Coconut source)
                    x = _coconut_match_set_name_x  #381 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #381 (line in Coconut source)
                    args = _coconut_match_set_name_args  #381 (line in Coconut source)
                    if (hasattr)(x, "_fields") and _is_kind(type(x), origin):  #381 (line in Coconut source)

                        return _coconut_tail_call_of(type(x))(*map(_convert, tuple.__iter__(x), _types_of_fields(type(x), args, origin)))  #382 (line in Coconut source)
                    else:  #381 (line in Coconut source)
                        _coconut_match_check_13 = False  #381 (line in Coconut source)

            if not _coconut_match_check_13:  #383 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #383 (line in Coconut source)
                if TYPE_CHECKING:  #383 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #383 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #383 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_sentinel  #383 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_sentinel  #383 (line in Coconut source)
                    x = _coconut_sentinel  #383 (line in Coconut source)
                    origin = _coconut_sentinel  #383 (line in Coconut source)
                    typ = _coconut_sentinel  #383 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("x" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("typ" in _coconut_match_kwargs)):  #383 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #383 (line in Coconut source)
                    _coconut_match_temp_90 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("typ")  #383 (line in Coconut source)
                    if (isinstance)(_coconut_match_args[1], type):  #383 (line in Coconut source)
                        _coconut_match_set_name_origin = _coconut_match_args[1]  #383 (line in Coconut source)
                        _coconut_match_set_name_typ = _coconut_match_temp_90  #383 (line in Coconut source)
                        if not _coconut_match_kwargs:  #383 (line in Coconut source)
                            _coconut_match_check_13 = True  #383 (line in Coconut source)
                if _coconut_match_check_13:  #383 (line in Coconut source)
                    x = _coconut_match_set_name_x  #383 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #383 (line in Coconut source)
                    typ = _coconut_match_set_name_typ  #383 (line in Coconut source)
                    if not getattr(origin, "_is_protocol", False):  #383 (line in Coconut source)

                        if (isinstance)(x, origin):  #384 (line in Coconut source)
                            return x  #384 (line in Coconut source)
                        return _coconut_tail_call_of(_mismatch)(x, typ)  #384 (line in Coconut source)
# a type variable, or something else that a value can't be checked against
                    else:  #383 (line in Coconut source)
                        _coconut_match_check_13 = False  #383 (line in Coconut source)

            if not _coconut_match_check_13:  #386 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #386 (line in Coconut source)
                if TYPE_CHECKING:  #386 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #386 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #386 (line in Coconut source)
                    x = _coconut_sentinel  #386 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("x" not in _coconut_match_kwargs):  #386 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #386 (line in Coconut source)
                    if not _coconut_match_kwargs:  #386 (line in Coconut source)
                        _coconut_match_check_13 = True  #386 (line in Coconut source)
                if _coconut_match_check_13:  #386 (line in Coconut source)
                    x = _coconut_match_set_name_x  #386 (line in Coconut source)

                    return x  #386 (line in Coconut source)



            if _coconut_match_check_13 is False:  #357 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _convert_to:', _coconut_match_args)  #357 (line in Coconut source)
            return None  #357 (line in Coconut source)

    _coconut_recursive_func_3 = _convert_to  #357 (line in Coconut source)



def _convert_to_any(x: T.Any, types: T.Tuple[T.Any, ...], typ: T.Any) -> T.Any:  #389 (line in Coconut source)
    """What was read as x, as the type of a union that needs no conversion, or else as the first that fits."""  #390 (line in Coconut source)
    converted = [r.result for r in (safe_call(_convert, x, tp) for tp in types) if r]  #391 (line in Coconut source)
    if not converted:  #392 (line in Coconut source)
        _mismatch(x, typ)  #393 (line in Coconut source)
    return next((y for y in converted if type(y) is type(x) and y == x), converted[0])  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_convert_to_any)  #389 (line in Coconut source)


def _types_of_fields(cls: T.Any, args: T.Tuple[T.Any, ...], owner: T.Any) -> T.Tuple[T.Any, ...]:  #397 (line in Coconut source)
    """The types of cls's fields, or None for each if its annotations can't be resolved (as for a local type)."""  #398 (line in Coconut source)
    types = safe_call(field_types, cls, args, owner).result_or(None)  #399 (line in Coconut source)
    return (None,) * len(cls._fields) if types is None else tuple(types.values())  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_types_of_fields)  #397 (line in Coconut source)


if TYPE_CHECKING:  #403 (line in Coconut source)
    @_coconut_tco  #403 (line in Coconut source)
    def _reads_as(typ: T.Any, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]:  #403 (line in Coconut source)
        """reads, for a type that might have a Read instance: its own __readsPrec__(d, s)."""  #403 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #403 (line in Coconut source)
else:  #403 (line in Coconut source)
    @_coconut_tco  #403 (line in Coconut source)
    @_coconut_match_params('0 typ, s', {"typ": 'T.Any', "s": 'str', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]'})  #404 (line in Coconut source)
    def _reads_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #403 (line in Coconut source)
        """reads, for a type that might have a Read instance: its own __readsPrec__(d, s)."""  #403 (line in Coconut source)

        _coconut_match_check_14 = False  # type: _coconut.bool  #403 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #403 (line in Coconut source)

        if TYPE_CHECKING:  #403 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #403 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #403 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #403 (line in Coconut source)
        if not _coconut_match_check_14:  #406 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #406 (line in Coconut source)
            if TYPE_CHECKING:  #406 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #406 (line in Coconut source)
                s = _coconut_sentinel  #406 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #406 (line in Coconut source)
                if _coconut_match_args[0] is None:  #406 (line in Coconut source)
                    _coconut_match_temp_91 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #406 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_91  #406 (line in Coconut source)
                    if not _coconut_match_kwargs:  #406 (line in Coconut source)
                        _coconut_match_check_14 = True  #406 (line in Coconut source)
            if _coconut_match_check_14:  #406 (line in Coconut source)
                s = _coconut_match_set_name_s  #406 (line in Coconut source)

                return _coconut_tail_call_of(reads)(s)  #406 (line in Coconut source)

        if not _coconut_match_check_14:  #407 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #407 (line in Coconut source)
            if TYPE_CHECKING:  #407 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #407 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_sentinel  #407 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #407 (line in Coconut source)
                typ = _coconut_sentinel  #407 (line in Coconut source)
                s = _coconut_sentinel  #407 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("typ" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #407 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("typ")  #407 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #407 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_match_temp_92  #407 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_93  #407 (line in Coconut source)
                if not _coconut_match_kwargs:  #407 (line in Coconut source)
                    _coconut_match_check_14 = True  #407 (line in Coconut source)
            if _coconut_match_check_14:  #407 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #407 (line in Coconut source)
                s = _coconut_match_set_name_s  #407 (line in Coconut source)
                if (defines)(unalias(typ), "__readsPrec__"):  #407 (line in Coconut source)

                    return _coconut_tail_call_of(method(unalias(typ), "__readsPrec__"))(0, s)  #407 (line in Coconut source)
                else:  #407 (line in Coconut source)
                    _coconut_match_check_14 = False  #407 (line in Coconut source)

        if not _coconut_match_check_14:  #408 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #408 (line in Coconut source)
            if TYPE_CHECKING:  #408 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #408 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #408 (line in Coconut source)
                s = _coconut_sentinel  #408 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #408 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #408 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_94  #408 (line in Coconut source)
                if not _coconut_match_kwargs:  #408 (line in Coconut source)
                    _coconut_match_check_14 = True  #408 (line in Coconut source)
            if _coconut_match_check_14:  #408 (line in Coconut source)
                s = _coconut_match_set_name_s  #408 (line in Coconut source)

                return _coconut_tail_call_of(reads)(s)  #408 (line in Coconut source)



        if _coconut_match_check_14 is False:  #403 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _reads_as:', _coconut_match_args)  #403 (line in Coconut source)




@_coconut_tco  #411 (line in Coconut source)
def read(s: str, typ: T.Any=None) -> T.Any:  #411 (line in Coconut source)
    """
    read :: Read a => String -> a
    -- read(s) parses s as Haskell syntax (see Read); read(s, T) also
    --  checks that the result is a T, converting the numbers and containers
    --  in it if necessary (e.g. read("1", float) == 1.0, and read("Just [1]",
    --  Maybe[T.List[float]]) == Just([1.0])). A type can read itself, with a static
    --  method __readsPrec__(d, s) that's a ReadS.
    """  #419 (line in Coconut source)
    _coconut_case_match_to_0 = [x for x, t in _reads_as(typ, s) if lex(t) == [("", ""),]]  #420 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #421 (line in Coconut source)
    if TYPE_CHECKING:  #421 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #421 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #421 (line in Coconut source)
        x = _coconut_sentinel  #421 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #421 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_case_match_to_0[0]  #421 (line in Coconut source)
        _coconut_case_match_check_0 = True  #421 (line in Coconut source)
    if _coconut_case_match_check_0:  #421 (line in Coconut source)
        x = _coconut_match_set_name_x  #421 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #421 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [x]:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #421 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #421 (line in Coconut source)
        return _coconut_tail_call_of(_convert)(x, typ)  #422 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #423 (line in Coconut source)
        if TYPE_CHECKING:  #423 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #423 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #423 (line in Coconut source)
            _coconut_case_match_check_0 = True  #423 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #423 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case []:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #423 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #423 (line in Coconut source)
            raise ValueError("Prelude.read: no parse")  #424 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #425 (line in Coconut source)
        if TYPE_CHECKING:  #425 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #425 (line in Coconut source)
        several = _coconut_case_match_to_0  #425 (line in Coconut source)
        return _coconut_tail_call_of(_only)([r.result for r in (safe_call(_convert, x, typ) for x in several) if r])  #426 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(read)  #411 (line in Coconut source)


def _only(xs: T.List[T.Any]) -> T.Any:  #429 (line in Coconut source)
    """The one of several parses that's of the type that was asked for."""  #430 (line in Coconut source)
    if len(xs) != 1:  #431 (line in Coconut source)
        raise ValueError("Prelude.read: ambiguous parse")  #432 (line in Coconut source)
    return xs[0]  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_only)  #429 (line in Coconut source)


__all__ = [  #436 (line in Coconut source)
    "Read",  #437 (line in Coconut source)
    "ReadS",  #438 (line in Coconut source)
    "lexDigits",  #439 (line in Coconut source)
    "readLitChar",  #440 (line in Coconut source)
    "lexLitChar",  #441 (line in Coconut source)
    "lex",  #442 (line in Coconut source)
    "readsPrec",  #443 (line in Coconut source)
    "reads",  #444 (line in Coconut source)
    "readParen",  #445 (line in Coconut source)
    "readList",  #446 (line in Coconut source)
    "read"]  #447 (line in Coconut source)
